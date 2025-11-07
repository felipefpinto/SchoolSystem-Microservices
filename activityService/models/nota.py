from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import relationship
from . import db

class Nota(db.Model):
    __tablename__ = 'notas'

    id = db.Column(db.Integer, primary_key=True, autoincrement=True) 
    nota = db.Column(db.Integer, nullable=False)
    aluno_id = db.Column(db.Integer, nullable=False)
    atividade_id = db.Column(db.Integer, nullable=False)

    def __repr__(self):
        return f"<Nota {self.nota}>"