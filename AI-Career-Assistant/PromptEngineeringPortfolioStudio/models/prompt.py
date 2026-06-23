from . import db
from datetime import datetime

class Prompt(db.Model):
    __tablename__ = 'prompts'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    title = db.Column(db.String(255), nullable=False)
    category = db.Column(db.String(64), nullable=False)
    prompt_text = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    versions = db.relationship('PromptVersion', backref='prompt', lazy=True, cascade='all, delete-orphan')
    evaluations = db.relationship('PromptEvaluation', backref='prompt', lazy=True, cascade='all, delete-orphan')
