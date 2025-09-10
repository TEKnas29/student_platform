from db import db
from datetime import datetime
from constants import STATUS_ORDER
class Student(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(255), nullable=False)
    email = db.Column(db.String(255), nullable=False, unique=True)
    phone = db.Column(db.String(50), nullable=False)
    highest_intake = db.Column(db.String(50))
    highest_status = db.Column(db.String(100))

    applications = db.relationship("Application", backref="student", cascade="all, delete-orphan")

class Application(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey("student.id"), nullable=False)
    university_name = db.Column(db.String(255), nullable=False)
    program_name = db.Column(db.String(255), nullable=False)
    intake = db.Column(db.String(50), nullable=False)
    status = db.Column(db.Enum(*STATUS_ORDER,name="Status"), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
