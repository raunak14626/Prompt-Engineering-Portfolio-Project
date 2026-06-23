from . import db
from datetime import datetime

class Achievement(db.Model):
    __tablename__ = 'achievements'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    achievement_type = db.Column(db.String(64), nullable=False)
    title = db.Column(db.String(255), nullable=False)
    description = db.Column(db.Text)
    date_achieved = db.Column(db.DateTime)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
