from flask import Blueprint, request, jsonify
from sqlalchemy.exc import IntegrityError
from models import db
from models.atividade import Atividade
from datetime import datetime 
from helpers.date_converter import date_converter
import requests

atividade_bp = Blueprint("atividade_bp", __name__)

@atividade_bp.route('/atividades', methods=['POST']) 
def criar_atividade():
    try:
        dados = request.get_json()
        turma_id= dados.get("turma_id")
        resposta = requests.get(f'http://management_service:3301/turmas/{turma_id}')
        if resposta.status_code != 200:
            return jsonify({"erro": "Turma não encontrada. Verifique o turma_id."}), 500
        professor_id= dados.get("professor_id")
        resposta = requests.get(f'http://management_service:3301/professores/{professor_id}')
        if resposta.status_code != 200:
            return jsonify({"erro": "Professor não encontrado. Verifique o professor_id."}), 500
        nova_atividade = Atividade(
            nome_atividade= dados.get("nome_atividade"),
            descricao= dados.get("descricao"),
            peso_porcento= dados.get("peso_porcento"),
            data_entrega= date_converter(dados.get("data_entrega")),
            turma_id= turma_id,
            professor_id= professor_id,
        )
        db.session.add(nova_atividade)
        db.session.commit()
        return jsonify({"mensagem":"Atividade criada com sucesso!"}), 201
    except IntegrityError:
        db.session.rollback()
        return jsonify({"erro": "Turma ou professor não encontrados. Verifique o turma_id e professor_id."}), 500

@atividade_bp.route('/atividades', methods=['GET'])
def listar_atividades():
    atividades = Atividade.query.all()
    lista = [
        {
            "id": atividade.id,
            "nome_atividade": atividade.nome_atividade,
            "descricao": atividade.descricao,
            "peso_porcento": atividade.peso_porcento,
            "data_entrega": atividade.data_entrega,
            "turma_id": atividade.turma_id,
            "professor_id": atividade.professor_id,
        }
        for atividade in atividades
    ]
    return jsonify({"Atividades": lista, "total_atividades": len(lista)}), 200      

@atividade_bp.route('/atividades/<int:id_atividade>', methods=['GET'])
def get_atividade(id_atividade):
    atividade = Atividade.query.get(id_atividade)
    if atividade:
        return jsonify(
            {
                "mensagem": "Atividade encontrada com sucesso!",
                "dados_atividade": {
                    "id": atividade.id,
                    "nome_atividade": atividade.nome_atividade,
                    "descricao": atividade.descricao,
                    "peso_porcento": atividade.peso_porcento,
                    "data_entrega": atividades.data_entrega,
                    "turma_id": atividade.turma_id,
                    "professor_id": atividade.professor_id,
                },
            }
        ), 200
    return jsonify({"mensagem": "Atividade não encontrada."}), 404  

@atividade_bp.route('/atividades/<int:id_atividade>', methods=['PUT'])
def atualizar_atividade(id_atividade):
    dados = request.get_json()
    atividade = Atividade.query.get(id_atividade)
    if atividade:
        atividade.nome_atividade = dados.get("nome_atividade", atividade.nome_atividade)
        atividade.descricao = dados.get("descricao", atividade.descricao)
        atividade.peso_porcento = dados.get("peso_porcento", atividade.peso_porcento)
        if "data_entrega" in dados:
            atividade.data_entrega = date_converter(dados["data_entrega"])
        atividade.turma_id = dados.get("turma_id", atividade.turma_id)
        resposta = requests.get(f'http://management_service:3301/turmas/{atividade.turma_id}')
        if resposta.status_code != 200:
            return jsonify({"erro": "Turma não encontrada. Verifique o turma_id."}), 500
        atividade.professor_id = dados.get("professor_id", atividade.professor_id)
        resposta = requests.get(f'http://management_service:3301/professores/{atividade.professor_id}')
        if resposta.status_code != 200:
            return jsonify({"erro": "Professor não encontrado. Verifique o professor_id."}), 500
        db.session.commit()
        return jsonify({"mensagem": "Atividade atualizada com sucesso!"}), 200
    return jsonify({"mensagem": "Atividade não encontrada."}), 404

@atividade_bp.route('/atividades/<int:id_atividade>', methods=['DELETE'])
def deletar_atividade(id_atividade):
    atividade = Atividade.query.get(id_atividade)
    if atividade:
        db.session.delete(atividade)
        db.session.commit()
        return jsonify({"mensagem": "Atividade deletada com sucesso!"}), 200
    return jsonify({"mensagem": "Atividade não encontrada."}), 404