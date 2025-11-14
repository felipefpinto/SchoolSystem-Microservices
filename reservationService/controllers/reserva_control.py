from flask import Blueprint, request, jsonify
from sqlalchemy.exc import IntegrityError
from models import db
from models.reserva import Reserva
from datetime import datetime 
from helpers.date_converter import date_converter
import requests

reserva_bp = Blueprint("reserva_bp", __name__)

@reserva_bp.route('/reservas', methods=['POST']) 
def criar_reserva():
    try:
        dados = request.get_json()
        turma_id = dados.get("turma_id")
        resposta = requests.get(f'http://management_service:3301/turmas/{turma_id}')
        if resposta.status_code != 200:
            return jsonify({"erro": "Turma não encontrada. Verifique o turma_id."}), 500

        nova_reserva = Reserva(
            num_sala = dados.get("num_sala"),
            lab = dados.get("lab"),
            turma_id = turma_id,
            data = date_converter(dados.get("data")),
        )
        db.session.add(nova_reserva)
        db.session.commit()

        return jsonify({"mensagem":"Reserva criada com sucesso!"}), 201
    except IntegrityError:
        db.session.rollback()
        return jsonify({"erro": "Erro ao criar a reserva."}), 500
    # try:
    #     dados = request.get_json()
    #     nova_reserva = Reserva(
    #         num_sala = dados.get("num_sala"),
    #         lab = dados.get("lab"),
    #         turma_id = dados.get("turma_id"),
    #         data = date_converter(dados.get("data")),
    #     )
    #     db.session.add(nova_reserva)
    #     db.session.commit()

    #     return jsonify({"mensagem":"Reserva criada com sucesso!"}), 201
    # except IntegrityError:
    #     db.session.rollback()
    #     return jsonify({"erro": "Turma não encontrada. Verifique o turma_id."}), 500


@reserva_bp.route('/reservas', methods=['GET'])
def listar_reservas():
    reservas = Reserva.query.all()
    lista = [
        {
            "id": reserva.id,
            "num_sala": reserva.num_sala,
            "lab": reserva.lab,
            "data": reserva.data,
            "turma_id": reserva.turma_id
        }
        for reserva in reservas
    ]
    return jsonify({"Reservas": lista, "total de reservas:": len(lista)}), 200      

@reserva_bp.route('/reservas/<int:id_reserva>', methods=['GET'])
def get_reserva(id_reserva):
    reserva = Reserva.query.get(id_reserva)
    if reserva:
        return jsonify(
            {
                "mensagem": "Reserva encontrada com sucesso!",
                "dados_reserva": {
                    "id": reserva.id,
                    "num_sala": reserva.num_sala,
                    "lab": reserva.lab,
                    "data": reserva.data,
                    "turma_id": reserva.turma_id
                },
            }
        ), 200
    return jsonify({"mensagem": "Reserva não encontrada."}), 404  

@reserva_bp.route('/reservas/<int:id_reserva>', methods=['PUT'])
def atualizar_reserva(id_reserva):
    dados = request.get_json()
    reserva = Reserva.query.get(id_reserva)
    if reserva:
        reserva.num_sala = dados.get("num_sala", reserva.num_sala)
        reserva.lab = dados.get("lab", reserva.lab)
        if "data" in dados:
            reserva.data = date_converter(dados["data"])
        reserva.turma_id = dados.get("turma_id", reserva.turma_id)
        resposta = requests.get(f'http://management_service:3301/turmas/{reserva.turma_id}')
        if resposta.status_code != 200:
            return jsonify({"erro": "Turma não encontrada. Verifique o turma_id."}), 500
        db.session.commit()
        return jsonify({"mensagem": "Reserva atualizada com sucesso!"}), 200
    return jsonify({"mensagem": "Reserva não encontrada."}), 404

@reserva_bp.route('/reservas/<int:id_reserva>', methods=['DELETE'])
def deletar_reserva(id_reserva):
    reserva = Reserva.query.get(id_reserva)
    if reserva:
        db.session.delete(reserva)
        db.session.commit()
        return jsonify({"mensagem": "Reserva deletada com sucesso!"}), 200
    return jsonify({"mensagem": "Reserva não encontrada."}), 404