from . import db
from datetime import datetime

class PromptEvaluation(db.Model):
    __tablename__ = 'prompt_evaluations'
    id = db.Column(db.Integer, primary_key=True)
    prompt_id = db.Column(db.Integer, db.ForeignKey('prompts.id'), nullable=False)
    clarity = db.Column(db.Integer)
    specificity = db.Column(db.Integer)
    context = db.Column(db.Integer)
    constraints = db.Column(db.Integer)
    structure = db.Column(db.Integer)
    overall = db.Column(db.Integer)
    suggestions = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
