from app import app, db
from models import Test, Question

def populate_db():
    with app.app_context():
        # Create tests
        pharmacy_test = Test(name='Pharmacy', description='Test your pharmacy knowledge.')
        knowledge_test = Test(name='Knowledge', description='General knowledge assessment.')
        personality_test = Test(name='Personality', description='Personality trait assessment.')

        db.session.add_all([pharmacy_test, knowledge_test, personality_test])
        db.session.commit()

        # Pharmacy questions (20-25)
        pharmacy_questions = [
            {"text": "What is the primary function of a pharmacist?", "options": {"A": "Dispensing medications", "B": "Diagnosing diseases", "C": "Performing surgery", "D": "Counseling patients"}, "correct": "A"},
            {"text": "Which drug is used to treat hypertension?", "options": {"A": "Aspirin", "B": "Lisinopril", "C": "Ibuprofen", "D": "Paracetamol"}, "correct": "B"},
            # Add more questions up to 20-25
            {"text": "What does OTC stand for?", "options": {"A": "Over The Counter", "B": "On The Clock", "C": "Out The Country", "D": "Over Time Charge"}, "correct": "A"},
            {"text": "Which vitamin is essential for blood clotting?", "options": {"A": "Vitamin A", "B": "Vitamin C", "C": "Vitamin D", "D": "Vitamin K"}, "correct": "D"},
            {"text": "What is the antidote for acetaminophen overdose?", "options": {"A": "Naloxone", "B": "Activated Charcoal", "C": "N-acetylcysteine", "D": "Atropine"}, "correct": "C"},
            {"text": "Which antibiotic is used for bacterial infections?", "options": {"A": "Amoxicillin", "B": "Insulin", "C": "Warfarin", "D": "Digoxin"}, "correct": "A"},
            {"text": "What does FDA stand for?", "options": {"A": "Food and Drug Administration", "B": "Federal Drug Agency", "C": "Food and Drug Authority", "D": "Federal Drug Administration"}, "correct": "A"},
            {"text": "Which drug class is used for diabetes?", "options": {"A": "Beta-blockers", "B": "Antihistamines", "C": "Antidiabetics", "D": "Antipsychotics"}, "correct": "C"},
            {"text": "What is the generic name for Advil?", "options": {"A": "Acetaminophen", "B": "Ibuprofen", "C": "Naproxen", "D": "Aspirin"}, "correct": "B"},
            {"text": "Which vaccine is for measles?", "options": {"A": "MMR", "B": "DTaP", "C": "Hep B", "D": "Polio"}, "correct": "A"},
            {"text": "What does Rx mean?", "options": {"A": "Recipe", "B": "Prescription", "C": "Reaction", "D": "Relax"}, "correct": "B"},
            {"text": "Which drug is a diuretic?", "options": {"A": "Furosemide", "B": "Metformin", "C": "Simvastatin", "D": "Omeprazole"}, "correct": "A"},
            {"text": "What is the shelf life of most medications?", "options": {"A": "1 year", "B": "2 years", "C": "Varies", "D": "10 years"}, "correct": "C"},
            {"text": "Which is a controlled substance?", "options": {"A": "Oxycodone", "B": "Tylenol", "C": "Benadryl", "D": "Vitamin C"}, "correct": "A"},
            {"text": "What does BID mean?", "options": {"A": "Twice a day", "B": "Once a day", "C": "Three times a day", "D": "As needed"}, "correct": "A"},
            {"text": "Which drug treats allergies?", "options": {"A": "Loratadine", "B": "Warfarin", "C": "Digoxin", "D": "Insulin"}, "correct": "A"},
            {"text": "What is compounding in pharmacy?", "options": {"A": "Mixing drugs", "B": "Selling drugs", "C": "Prescribing drugs", "D": "Storing drugs"}, "correct": "A"},
            {"text": "Which vitamin deficiency causes scurvy?", "options": {"A": "Vitamin A", "B": "Vitamin B12", "C": "Vitamin C", "D": "Vitamin D"}, "correct": "C"},
            {"text": "What is the role of a pharmacist in vaccination?", "options": {"A": "Administer vaccines", "B": "Develop vaccines", "C": "Sell vaccines", "D": "All of the above"}, "correct": "A"},
            {"text": "Which drug is an anticoagulant?", "options": {"A": "Heparin", "B": "Insulin", "C": "Metformin", "D": "Aspirin"}, "correct": "A"},
            {"text": "What does PRN mean?", "options": {"A": "As needed", "B": "Every hour", "C": "Twice daily", "D": "Once daily"}, "correct": "A"},
            {"text": "Which is a statin drug?", "options": {"A": "Atorvastatin", "B": "Lisinopril", "C": "Amlodipine", "D": "Furosemide"}, "correct": "A"},
            {"text": "What is the purpose of a drug interaction check?", "options": {"A": "Check for allergies", "B": "Check for side effects", "C": "Check for drug combinations", "D": "Check for dosage"}, "correct": "C"},
            {"text": "Which organization regulates drugs?", "options": {"A": "FDA", "B": "WHO", "C": "CDC", "D": "NIH"}, "correct": "A"},
            {"text": "What is bioavailability?", "options": {"A": "Drug absorption rate", "B": "Drug shelf life", "C": "Drug cost", "D": "Drug color"}, "correct": "A"}
        ]

        for q in pharmacy_questions:
            question = Question(test_id=pharmacy_test.id, question_text=q["text"], options=q["options"], correct_answer=q["correct"])
            db.session.add(question)

        # Knowledge questions (20-25)
        knowledge_questions = [
            {"text": "What is the capital of France?", "options": {"A": "Paris", "B": "London", "C": "Berlin", "D": "Madrid"}, "correct": "A"},
            {"text": "Who wrote 'To Kill a Mockingbird'?", "options": {"A": "Harper Lee", "B": "J.K. Rowling", "C": "Mark Twain", "D": "Ernest Hemingway"}, "correct": "A"},
            # Add more up to 20-25
            {"text": "What is the largest planet?", "options": {"A": "Earth", "B": "Mars", "C": "Jupiter", "D": "Saturn"}, "correct": "C"},
            {"text": "What is 2 + 2?", "options": {"A": "3", "B": "4", "C": "5", "D": "6"}, "correct": "B"},
            {"text": "Who painted the Mona Lisa?", "options": {"A": "Leonardo da Vinci", "B": "Pablo Picasso", "C": "Vincent van Gogh", "D": "Michelangelo"}, "correct": "A"},
            {"text": "What is the chemical symbol for water?", "options": {"A": "H2O", "B": "CO2", "C": "O2", "D": "NaCl"}, "correct": "A"},
            {"text": "What year did World War II end?", "options": {"A": "1945", "B": "1939", "C": "1950", "D": "1940"}, "correct": "A"},
            {"text": "What is the square root of 16?", "options": {"A": "2", "B": "4", "C": "6", "D": "8"}, "correct": "B"},
            {"text": "Who discovered penicillin?", "options": {"A": "Alexander Fleming", "B": "Marie Curie", "C": "Albert Einstein", "D": "Isaac Newton"}, "correct": "A"},
            {"text": "What is the longest river?", "options": {"A": "Amazon", "B": "Nile", "C": "Yangtze", "D": "Mississippi"}, "correct": "B"},
            {"text": "What is the currency of Japan?", "options": {"A": "Yen", "B": "Won", "C": "Ringgit", "D": "Baht"}, "correct": "A"},
            {"text": "Who was the first president of the USA?", "options": {"A": "George Washington", "B": "Abraham Lincoln", "C": "Thomas Jefferson", "D": "John Adams"}, "correct": "A"},
            {"text": "What is the boiling point of water?", "options": {"A": "100°C", "B": "0°C", "C": "50°C", "D": "200°C"}, "correct": "A"},
            {"text": "What is the capital of Australia?", "options": {"A": "Sydney", "B": "Melbourne", "C": "Canberra", "D": "Brisbane"}, "correct": "C"},
            {"text": "Who wrote '1984'?", "options": {"A": "George Orwell", "B": "Aldous Huxley", "C": "Ray Bradbury", "D": "Philip K. Dick"}, "correct": "A"},
            {"text": "What is the atomic number of carbon?", "options": {"A": "6", "B": "8", "C": "12", "D": "14"}, "correct": "A"},
            {"text": "What is the largest ocean?", "options": {"A": "Atlantic", "B": "Indian", "C": "Pacific", "D": "Arctic"}, "correct": "C"},
            {"text": "Who invented the telephone?", "options": {"A": "Alexander Graham Bell", "B": "Thomas Edison", "C": "Nikola Tesla", "D": "Guglielmo Marconi"}, "correct": "A"},
            {"text": "What is the capital of Brazil?", "options": {"A": "Rio de Janeiro", "B": "São Paulo", "C": "Brasília", "D": "Salvador"}, "correct": "C"},
            {"text": "What is photosynthesis?", "options": {"A": "Plant respiration", "B": "Plant growth", "C": "Energy production in plants", "D": "Water absorption"}, "correct": "C"},
            {"text": "Who was the first man on the moon?", "options": {"A": "Neil Armstrong", "B": "Buzz Aldrin", "C": "Yuri Gagarin", "D": "John Glenn"}, "correct": "A"},
            {"text": "What is the speed of light?", "options": {"A": "300,000 km/s", "B": "150,000 km/s", "C": "500,000 km/s", "D": "1,000,000 km/s"}, "correct": "A"},
            {"text": "What is the capital of India?", "options": {"A": "Mumbai", "B": "Delhi", "C": "Kolkata", "D": "Chennai"}, "correct": "B"},
            {"text": "Who painted 'The Starry Night'?", "options": {"A": "Vincent van Gogh", "B": "Claude Monet", "C": "Pablo Picasso", "D": "Salvador Dali"}, "correct": "A"},
            {"text": "What is the chemical formula for table salt?", "options": {"A": "NaCl", "B": "H2O", "C": "CO2", "D": "O2"}, "correct": "A"}
        ]

        for q in knowledge_questions:
            question = Question(test_id=knowledge_test.id, question_text=q["text"], options=q["options"], correct_answer=q["correct"])
            db.session.add(question)

        # Personality questions (20-25) - These are sample, personality tests are subjective
        personality_questions = [
            {"text": "Do you prefer working alone or in a team?", "options": {"A": "Alone", "B": "Team", "C": "Depends", "D": "Neither"}, "correct": "C"},  # No correct, but for simplicity
            {"text": "How do you handle stress?", "options": {"A": "Calmly", "B": "Anxiously", "C": "Ignore it", "D": "Seek help"}, "correct": "A"},
            # Add more
            {"text": "Are you an introvert or extrovert?", "options": {"A": "Introvert", "B": "Extrovert", "C": "Ambivert", "D": "Neither"}, "correct": "C"},
            {"text": "Do you plan ahead or go with the flow?", "options": {"A": "Plan", "B": "Flow", "C": "Both", "D": "Neither"}, "correct": "C"},
            {"text": "How creative are you?", "options": {"A": "Very", "B": "Somewhat", "C": "Not at all", "D": "Average"}, "correct": "B"},
            {"text": "Do you like routine?", "options": {"A": "Yes", "B": "No", "C": "Sometimes", "D": "Never"}, "correct": "C"},
            {"text": "How empathetic are you?", "options": {"A": "Very", "B": "Somewhat", "C": "Not at all", "D": "Average"}, "correct": "B"},
            {"text": "Do you take risks?", "options": {"A": "Yes", "B": "No", "C": "Sometimes", "D": "Calculated"}, "correct": "D"},
            {"text": "Are you optimistic?", "options": {"A": "Yes", "B": "No", "C": "Realistic", "D": "Pessimistic"}, "correct": "A"},
            {"text": "How do you make decisions?", "options": {"A": "Logically", "B": "Emotionally", "C": "Intuitively", "D": "By chance"}, "correct": "A"},
            {"text": "Do you like change?", "options": {"A": "Yes", "B": "No", "C": "Sometimes", "D": "Never"}, "correct": "C"},
            {"text": "Are you detail-oriented?", "options": {"A": "Yes", "B": "No", "C": "Somewhat", "D": "Not at all"}, "correct": "A"},
            {"text": "How competitive are you?", "options": {"A": "Very", "B": "Somewhat", "C": "Not at all", "D": "Average"}, "correct": "B"},
            {"text": "Do you prefer facts or feelings?", "options": {"A": "Facts", "B": "Feelings", "C": "Both", "D": "Neither"}, "correct": "C"},
            {"text": "Are you patient?", "options": {"A": "Yes", "B": "No", "C": "Sometimes", "D": "Never"}, "correct": "A"},
            {"text": "How adaptable are you?", "options": {"A": "Very", "B": "Somewhat", "C": "Not at all", "D": "Average"}, "correct": "B"},
            {"text": "Do you like helping others?", "options": {"A": "Yes", "B": "No", "C": "Sometimes", "D": "Never"}, "correct": "A"},
            {"text": "Are you a leader?", "options": {"A": "Yes", "B": "No", "C": "Follower", "D": "Situational"}, "correct": "D"},
            {"text": "How organized are you?", "options": {"A": "Very", "B": "Somewhat", "C": "Not at all", "D": "Average"}, "correct": "B"},
            {"text": "Do you enjoy learning?", "options": {"A": "Yes", "B": "No", "C": "Sometimes", "D": "Never"}, "correct": "A"},
            {"text": "Are you confident?", "options": {"A": "Yes", "B": "No", "C": "Somewhat", "D": "Overconfident"}, "correct": "A"},
            {"text": "How do you handle failure?", "options": {"A": "Learn from it", "B": "Give up", "C": "Ignore it", "D": "Blame others"}, "correct": "A"},
            {"text": "Do you like routine tasks?", "options": {"A": "Yes", "B": "No", "C": "Sometimes", "D": "Never"}, "correct": "C"},
            {"text": "Are you imaginative?", "options": {"A": "Yes", "B": "No", "C": "Somewhat", "D": "Not at all"}, "correct": "A"},
            {"text": "How social are you?", "options": {"A": "Very", "B": "Somewhat", "C": "Not at all", "D": "Average"}, "correct": "B"}
        ]

        for q in personality_questions:
            question = Question(test_id=personality_test.id, question_text=q["text"], options=q["options"], correct_answer=q["correct"])
            db.session.add(question)

        db.session.commit()
        print("Database populated successfully.")

if __name__ == '__main__':
    populate_db()
