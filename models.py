from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()


class UploadedFile(db.Model):
    __tablename__ = "uploaded_files"

    id = db.Column(db.Integer, primary_key=True)
    filename = db.Column(db.String(255), nullable=False)
    file_type = db.Column(db.String(50), nullable=False)
    upload_date = db.Column(db.DateTime, default=datetime.utcnow)
    data = db.Column(db.JSON, nullable=False)

    analysis_results = db.relationship(
        "AnalysisResult",
        backref="file",
        cascade="all, delete-orphan"
    )


class AnalysisResult(db.Model):
    __tablename__ = "analysis_results"

    id = db.Column(db.Integer, primary_key=True)
    file_id = db.Column(db.Integer, db.ForeignKey("uploaded_files.id"))
    mean = db.Column(db.JSON)
    median = db.Column(db.JSON)
    correlation = db.Column(db.JSON)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
