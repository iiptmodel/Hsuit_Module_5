# How to Run the Online Assessment Platform

This guide explains how to set up and run the Online Assessment application locally.

## Prerequisites

Before running the application, ensure you have the following installed on your system:
1. **Python 3.8+**
2. **PostgreSQL**
3. **Ollama** (for running the local AI feedback model)

## Step 1: Database Setup

The application uses PostgreSQL to store user assessments, test questions, and reports.
1. Open your PostgreSQL terminal or pgAdmin.
2. Create a database named `assessment_db`:
   ```sql
   CREATE DATABASE assessment_db;
   ```
3. Ensure your PostgreSQL credentials match the settings in `config.py`. By default, it expects a `postgresql://` URI defined in the application configuration. Update `config.py` if your database uses a different user/password.

## Step 2: Install Python Dependencies

Create a virtual environment to keep your dependencies isolated:

```bash
# Create and activate virtual environment (Windows)
python -m venv venv
venv\Scripts\activate

# Install requirements
pip install flask flask-sqlalchemy psycopg2-binary requests bleach faiss-cpu numpy
```

## Step 3: Set up Ollama (AI Engine)

The application uses Ollama to generate intelligent, personalized feedback on test results.
1. Start the Ollama server if it is not already running.
2. Pull the required `gemma2:2b` model:
   ```bash
   ollama pull gemma2:2b
   ```
3. Ensure Ollama is running and accessible at `http://localhost:11434`.

## Step 4: Populate the Database

Before running the app, you need to create the database tables and populate them with the default tests (Pharmacy, Knowledge, Personality) and their questions.

Run the population script:
```bash
python populate_db.py
```

## Step 5: Run the Application

Once the database is populated and Ollama is running, start the Flask server:

```bash
python run.py
```

The application will be accessible in your web browser at:
**http://localhost:5000**
