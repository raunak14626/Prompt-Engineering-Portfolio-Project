from . import db
from datetime import datetime

class BestPrompt(db.Model):
    __tablename__ = 'best_prompts'
    id = db.Column(db.Integer, primary_key=True)
    prompt_id = db.Column(db.Integer, db.ForeignKey('prompts.id'), nullable=False)
    score = db.Column(db.Integer, nullable=False)
    saved_at = db.Column(db.DateTime, default=datetime.utcnow)

    prompt = db.relationship('Prompt', backref='best_prompts', lazy=True)
