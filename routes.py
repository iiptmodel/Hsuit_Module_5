from flask import render_template, request, redirect, url_for, jsonify, session
from app import app, db
from models import User, Test, Question, Answer, Report, VectorDB
import requests
import json
import re
import bleach  # For output sanitization

OLLAMA_URL = 'http://localhost:11434/api/generate'  # Default Ollama API endpoint

@app.route('/')
def index():
    tests = Test.query.all()
    return render_template('index.html', tests=tests)

@app.route('/test/<int:test_id>', methods=['GET', 'POST'])
def take_test(test_id):
    test = Test.query.get_or_404(test_id)
    questions = Question.query.filter_by(test_id=test_id).all()

    if request.method == 'POST':
        user_name = bleach.clean(request.form.get('user_name', '').strip())
        user_email = bleach.clean(request.form.get('user_email', '').strip())

        # Input validation
        if not user_name or not user_email:
            return "Invalid input: Name and email are required.", 400
        if not re.match(r'^[^@]+@[^@]+\.[^@]+$', user_email):
            return "Invalid email format.", 400

        # Create or get user
        user = User.query.filter_by(email=user_email).first()
        if not user:
            user = User(name=user_name, email=user_email)
            db.session.add(user)
            db.session.commit()

        # Save answers
        answers = []
        for question in questions:
            selected = request.form.get(f'question_{question.id}')
            if selected:
                answer = Answer(user_id=user.id, question_id=question.id, selected_answer=selected)
                db.session.add(answer)
                answers.append({'question': question.question_text, 'selected': selected, 'correct': question.correct_answer})

        db.session.commit()

        # Generate assessment with Ollama
        score, feedback = generate_assessment(test.name, answers)

        # Save report
        report = Report(user_id=user.id, test_id=test_id, score=score, feedback=feedback)
        db.session.add(report)
        db.session.commit()

        return redirect(url_for('view_report', report_id=report.id))

    return render_template('test.html', test=test, questions=questions)

@app.route('/report/<int:report_id>')
def view_report(report_id):
    report = Report.query.get_or_404(report_id)
    user = User.query.get(report.user_id)
    test = Test.query.get(report.test_id)
    return render_template('report.html', report=report, user=user, test=test)

def generate_assessment(test_name, answers):
    correct_count = sum(1 for ans in answers if ans['selected'] == ans['correct'])
    total = len(answers)
    score = (correct_count / total) * 100 if total > 0 else 0

    prompt = f"Assess the following answers for a {test_name} test. The user scored {correct_count}/{total}. Provide detailed feedback in the following structured format:\n\n**Strengths:**\n- [List strengths as bullet points]\n\n**Weaknesses:**\n- [List weaknesses as bullet points]\n\n**Recommendations:**\n- [List recommendations as bullet points]\n\nEnsure each section has multiple bullet points, and keep them concise and actionable.\n\n"
    for ans in answers:
        prompt += f"Question: {ans['question']}\nSelected: {ans['selected']}\nCorrect: {ans['correct']}\n\n"

    payload = {
        'model': 'gemma2:2b',  # Using mistral model, ensure it's pulled in Ollama
        'prompt': prompt,
        'stream': False
    }

    try:
        response = requests.post(OLLAMA_URL, json=payload, timeout=120)
        if response.status_code == 200:
            result = response.json()['response']
            # Sanitize the result by removing special characters, keeping only letters, numbers, spaces, periods, commas, newlines, and hyphens for bullet points
            sanitized_result = re.sub(r'[^a-zA-Z0-9\s.,\n-]', '', result)
            feedback = f"Score: {score:.2f}/100\n\n{sanitized_result}"
            return score, feedback
        else:
            feedback = f"Score: {score:.2f}/100\n\nError generating detailed feedback. Please ensure Ollama is running."
            return score, feedback
    except Exception as e:
        feedback = f"Score: {score:.2f}/100\n\nError: {str(e)}. Ollama may not be running."
        return score, feedback
