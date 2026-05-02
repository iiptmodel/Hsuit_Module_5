# Project Documentation: Online Assessment Platform

## Overview
This project is a Flask-based web application designed to conduct online tests and provide intelligent, AI-generated feedback. Users can take tests across various categories (e.g., Pharmacy, General Knowledge, Personality). Upon completion, the system scores the test and integrates with a local LLM via Ollama to generate personalized strengths, weaknesses, and recommendations. 

## Architecture & Core Modules

The system is organized into several key Python files:

### 1. `run.py` & `app.py` (Initialization)
- **`run.py`**: The entry point for starting the web server.
- **`app.py`**: Initializes the Flask application, configures the database connection via SQLAlchemy, and registers the application routes.

### 2. `config.py` (Configuration)
Contains crucial application settings.
- Manages the `SECRET_KEY` for Flask sessions.
- Defines the `SQLALCHEMY_DATABASE_URI` to connect the application to the PostgreSQL `assessment_db`.

### 3. `models.py` (Database Schemas)
Uses SQLAlchemy to define the database tables.
- **`User`**: Stores user information (name, email).
- **`Test`**: Represents the different types of available assessments (e.g., Pharmacy, Personality).
- **`Question`**: Stores individual questions linked to a specific `Test`, containing the question text and multiple-choice options (stored as JSON).
- **`Answer`**: Records the user's selected answers during a test.
- **`Report`**: Stores the final generated assessment report, including the numerical score and the text-based AI feedback.
- **`KnowledgeBase`**: A table intended for integrating FAISS-based vector search for advanced AI knowledge retrieval in the future.

### 4. `routes.py` (API and View Logic)
Handles all web traffic and business logic.
- **`GET /`**: Home page displaying the list of available tests.
- **`GET/POST /test/<test_id>`**: 
  - On GET: Renders the test form, fetching all related questions from the database.
  - On POST: Handles test submission. It sanitizes input using `bleach` to prevent XSS attacks, saves the user data, calculates the score, and sends a prompt to Ollama to generate comprehensive feedback. Finally, it saves the generated `Report`.
- **`GET /report/<report_id>`**: Displays the final test report, showing the score and the AI-generated feedback.

### 5. `populate_db.py` (Data Seeding)
A utility script used during initial setup.
- Drops existing tables to ensure a clean slate, then creates fresh tables based on `models.py`.
- Injects standard questions and options for the "Pharmacy", "General Knowledge", and "Personality" tests into the database so the application is immediately usable.

## AI Integration Flow
When a user submits a test:
1. The backend calculates a numerical score based on correct answers.
2. A customized prompt is constructed, summarizing the user's test type, score, and potentially their specific answers.
3. This prompt is sent via an HTTP request (`requests` module) to the local Ollama instance running the `gemma2:2b` model.
4. Ollama processes the context and returns a structured response (Strengths, Weaknesses, Recommendations).
5. The feedback is rendered to the user and saved to the PostgreSQL database for future reference.

## Security Features
- **Input Sanitization**: Utilizes the `bleach` library to strip potentially malicious HTML/JS tags from user inputs, protecting against Cross-Site Scripting (XSS).
- **ORM**: SQLAlchemy abstracts database transactions, preventing SQL Injection attacks.
