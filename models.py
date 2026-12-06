# models.py
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


class Task(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False)
    owner_id = db.Column(db.String(100), nullable=False, index=True)
    done = db.Column(db.Boolean, nullable=False, default=False)