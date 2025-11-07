from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import relationship
from . import db

class Reserva(db.Model):
    __tablename__ = 'reserva'

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    num_sala = db.Column(db.Integer, nullable=False) 
    lab = db.Column(db.Boolean, nullable=False)
    data = db.Column(db.Date, nullable=True)
    turma_id = db.Column(db.Integer, nullable=False)

    def __repr__(self):
        return f"<Reserva {self.id} - {self.turma.nome}>" 