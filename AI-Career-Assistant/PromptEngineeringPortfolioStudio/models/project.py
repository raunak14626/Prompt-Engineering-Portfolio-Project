from . import db
from datetime import datetime

class Project(db.Model):
    __tablename__ = 'projects'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    title = db.Column(db.String(255), nullable=False)
    category = db.Column(db.String(64))
    description = db.Column(db.Text)
    technologies = db.Column(db.String(255))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
