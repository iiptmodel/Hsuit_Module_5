from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import faiss
import numpy as np
import pickle
import os

db = SQLAlchemy()

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class Test(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)  # Pharmacy, Knowledge, Personality
    description = db.Column(db.Text)

class Question(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    test_id = db.Column(db.Integer, db.ForeignKey('test.id'), nullable=False)
    question_text = db.Column(db.Text, nullable=False)
    options = db.Column(db.JSON, nullable=False)  # List of options
    correct_answer = db.Column(db.String(10), nullable=False)  # e.g., 'A', 'B', etc.

class Answer(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    question_id = db.Column(db.Integer, db.ForeignKey('question.id'), nullable=False)
    selected_answer = db.Column(db.String(10), nullable=False)

class Report(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    test_id = db.Column(db.Integer, db.ForeignKey('test.id'), nullable=False)
    score = db.Column(db.Float, nullable=False)
    feedback = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class KnowledgeBase(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    content = db.Column(db.Text, nullable=False)  # Medical knowledge text
    embedding = db.Column(db.PickleType, nullable=False)  # FAISS embedding
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

# VectorDB class for FAISS operations
class VectorDB:
    def __init__(self, dimension=384):  # Assuming embedding dimension, adjust as needed
        self.dimension = dimension
        self.index = faiss.IndexFlatL2(dimension)
        self.metadata = []

    def add_embedding(self, embedding, metadata):
        self.index.add(np.array([embedding], dtype=np.float32))
        self.metadata.append(metadata)

    def search(self, query_embedding, k=5):
        distances, indices = self.index.search(np.array([query_embedding], dtype=np.float32), k)
        results = []
        for i, idx in enumerate(indices[0]):
            if idx < len(self.metadata):
                results.append((self.metadata[idx], distances[0][i]))
        return results

    def save(self, path):
        faiss.write_index(self.index, path + '.index')
        with open(path + '.metadata', 'wb') as f:
            pickle.dump(self.metadata, f)

    def load(self, path):
        self.index = faiss.read_index(path + '.index')
        with open(path + '.metadata', 'rb') as f:
            self.metadata = pickle.load(f)

# Global vector DB instance
vector_db = VectorDB()
if os.path.exists('vector_db.index'):
    vector_db.load('vector_db')
