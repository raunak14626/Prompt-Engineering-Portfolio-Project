from . import db
from datetime import datetime

class Skill(db.Model):
    __tablename__ = 'skills'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    skill_name = db.Column(db.String(128), nullable=False)
    proficiency = db.Column(db.String(50), default='Intermediate')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
