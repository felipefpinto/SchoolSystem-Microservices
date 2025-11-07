from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import relationship
from . import db

class Atividade(db.Model):
    __tablename__ = 'atividades'

    id = db.Column(db.Integer, primary_key=True, autoincrement=True) 
    nome_atividade = db.Column(db.String(200), nullable=False)
    descricao = db.Column(db.String(500), nullable=False)
    peso_porcento = db.Column(db.Integer, nullable=False)    
    data_entrega = db.Column(db.Date, nullable=True)
    turma_id = db.Column(db.Integer, nullable=False)
    professor_id = db.Column(db.Integer, nullable=False)

    def __repr__(self):
        return f"<Atividade {self.nome_atividade} - {self.turma.nome} - {self.professor.nome}>" 