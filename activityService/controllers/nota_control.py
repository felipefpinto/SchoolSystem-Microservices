# from flask import Blueprint, request, jsonify
# from sqlalchemy.exc import IntegrityError
# from models import db
# from models.nota import Nota
# from models.atividade import Atividade
# from datetime import datetime
# import requests

# nota_bp = Blueprint("nota_bp", __name__)

# resposta = requests.get('http://management_service:3301/alunos')
# aluno = Aluno.query.get(aluno_id)


# @nota_bp.route('/notas', methods=['POST'])
# def atribuir_nota():
#     try:
#         dados = request.get_json()
#         nota_valor = dados.get("nota")
#         aluno_id = dados.get("aluno_id")
#         atividade_id = dados.get("atividade_id")

#         if nota_valor is None or aluno_id is None or atividade_id is None:
#             return jsonify({"erro": "Campos 'nota', 'aluno_id' e 'atividade_id' são obrigatórios."}), 400


#         try:
#             nota_valor = float(nota_valor)
#         except ValueError:
#             return jsonify({"erro": "O valor da nota deve ser numérico."}), 400

#         if nota_valor < 0 or nota_valor > 10:
#             return jsonify({"erro": "A nota deve estar entre 0 e 10."}), 400

#         atividade = Atividade.query.get(atividade_id)

#         if not aluno:
#             return jsonify({"erro": f"Aluno com ID {aluno_id} não encontrado."}), 404
#         if not atividade:
#             return jsonify({"erro": f"Atividade com ID {atividade_id} não encontrada."}), 404

#         nova_nota = Nota(
#             nota=nota_valor,
#             aluno_id=aluno_id,
#             atividade_id=atividade_id
#         )
#         db.session.add(nova_nota)
#         db.session.commit()

#         return jsonify({"mensagem": "Nota atribuída com sucesso!"}), 201

#     except IntegrityError:
#         db.session.rollback()
#         return jsonify({"erro": "Erro de integridade no banco de dados."}), 400

# @nota_bp.route('/notas', methods=['GET'])
# def listar_notas():
#     notas = Nota.query.all()
#     lista = [
#         {
#             "id": nota.id,
#             "nota": nota.nota,
#             "aluno_id": nota.aluno_id,
#             "atividade_id": nota.atividade_id
#         }
#         for nota in notas
#     ]
#     return jsonify({"notas": lista, "total_notas": len(lista)}), 200


# @nota_bp.route('/notas/<int:id_nota>', methods=['GET'])
# def get_nota(id_nota):
#     nota = Nota.query.get(id_nota)
#     if nota:
#         return jsonify(
#             {
#                 "mensagem": "Nota encontrada com sucesso!",
#                 "dados_nota": {
#                     "id": nota.id,
#                     "nota": nota.nota,
#                     "aluno_id": nota.aluno_id,
#                     "atividade_id": nota.atividade_id
#                 },
#             }
#         ), 200
#     return jsonify({"mensagem": "Nota não encontrada."}), 404


# @nota_bp.route('/notas/<int:id_nota>', methods=['PUT'])
# def atualizar_nota(id_nota):
#     dados = request.get_json()
#     nota = Nota.query.get(id_nota)
#     if not nota:
#         return jsonify({"mensagem": "Nota não encontrada."}), 404
#     if "nota" in dados:
#         try:
#             valor = float(dados["nota"])
#             if valor < 0 or valor > 10:
#                 return jsonify({"erro": "A nota deve estar entre 0 e 10."}), 400
#             nota.nota = valor
#         except ValueError:
#             return jsonify({"erro": "O valor da nota deve ser numérico."}), 400
#     if "aluno_id" in dados:
#         aluno = Aluno.query.get(dados["aluno_id"])
#         if not aluno:
#             return jsonify({"erro": f"Aluno com ID {dados['aluno_id']} não encontrado."}), 404
#         nota.aluno_id = dados["aluno_id"]

#     if "atividade_id" in dados:
#         atividade = Atividade.query.get(dados["atividade_id"])
#         if not atividade:
#             return jsonify({"erro": f"Atividade com ID {dados['atividade_id']} não encontrada."}), 404
#         nota.atividade_id = dados["atividade_id"]

#     db.session.commit()
#     return jsonify({"mensagem": "Nota atualizada com sucesso!"}), 200

# @nota_bp.route('/notas/<int:id_nota>', methods=['DELETE'])
# def deletar_nota(id_nota):
#     try:
#         nota = Nota.query.get(id_nota)
#         if not nota:
#             return jsonify({"mensagem": "Nota não encontrada."}), 404
#         db.session.delete(nota)
#         db.session.commit()
#         return jsonify({"mensagem": "Nota deletada com sucesso!"}), 200
#     except IntegrityError:
#         db.session.rollback()
#         return jsonify({"mensagem": "Não é possível excluir a nota devido a restrições de integridade."}), 400

from flask import Blueprint, request, jsonify
from sqlalchemy.exc import IntegrityError
from models import db
from models.nota import Nota
from models.atividade import Atividade
import requests

nota_bp = Blueprint("nota_bp", __name__)

@nota_bp.route('/notas', methods=['POST'])
def atribuir_nota():
    try:
        dados = request.get_json()
        nota_valor = dados.get("nota")
        aluno_id = dados.get("aluno_id")
        atividade_id = dados.get("atividade_id")

        # Verificação de campos obrigatórios
        if nota_valor is None or aluno_id is None or atividade_id is None:
            return jsonify({"erro": "Campos 'nota', 'aluno_id' e 'atividade_id' são obrigatórios."}), 400

        # Converter nota para número
        try:
            nota_valor = float(nota_valor)
        except ValueError:
            return jsonify({"erro": "O valor da nota deve ser numérico."}), 400

        # Verificar faixa de nota
        if nota_valor < 0 or nota_valor > 10:
            return jsonify({"erro": "A nota deve estar entre 0 e 10."}), 400

        # Verificar existência do aluno no management_service
        resposta_aluno = requests.get(f'http://management_service:3301/alunos/{aluno_id}')
        if resposta_aluno.status_code != 200:
            return jsonify({"erro": f"Aluno com ID {aluno_id} não encontrado."}), 404

        # Verificar existência da atividade no banco local
        atividade = Atividade.query.get(atividade_id)
        if not atividade:
            return jsonify({"erro": f"Atividade com ID {atividade_id} não encontrada."}), 404

        # Criar nota
        nova_nota = Nota(
            nota=nota_valor,
            aluno_id=aluno_id,
            atividade_id=atividade_id
        )
        db.session.add(nova_nota)
        db.session.commit()

        return jsonify({"mensagem": "Nota atribuída com sucesso!"}), 201

    except IntegrityError:
        db.session.rollback()
        return jsonify({"erro": "Erro de integridade no banco de dados."}), 400


@nota_bp.route('/notas', methods=['GET'])
def listar_notas():
    notas = Nota.query.all()
    lista = [
        {
            "id": nota.id,
            "nota": nota.nota,
            "aluno_id": nota.aluno_id,
            "atividade_id": nota.atividade_id
        }
        for nota in notas
    ]
    return jsonify({"notas": lista, "total_notas": len(lista)}), 200

@nota_bp.route('/notas/<int:id_nota>', methods=['GET'])
def get_nota(id_nota):
    nota = Nota.query.get(id_nota)
    if nota:
        return jsonify(
            {
                "mensagem": "Nota encontrada com sucesso!",
                "dados_nota": {
                    "id": nota.id,
                    "nota": nota.nota,
                    "aluno_id": nota.aluno_id,
                    "atividade_id": nota.atividade_id
                },
            }
        ), 200
    return jsonify({"mensagem": "Nota não encontrada."}), 404

@nota_bp.route('/notas/<int:id_nota>', methods=['PUT'])
def atualizar_nota(id_nota):
    dados = request.get_json()
    nota = Nota.query.get(id_nota)
    
    if not nota:
        return jsonify({"mensagem": "Nota não encontrada."}), 404

    # Atualizar valor da nota
    if "nota" in dados:
        try:
            valor = float(dados["nota"])
        except ValueError:
            return jsonify({"erro": "O valor da nota deve ser numérico."}), 400
        
        if valor < 0 or valor > 10:
            return jsonify({"erro": "A nota deve estar entre 0 e 10."}), 400
        
        nota.nota = valor

    # Atualizar aluno_id com validação via outro microserviço
    if "aluno_id" in dados:
        try:
            aluno_id = int(dados["aluno_id"])
        except ValueError:
            return jsonify({"erro": "O ID do aluno deve ser numérico."}), 400
        
        resposta_aluno = requests.get(f'http://management_service:3301/alunos/{aluno_id}')
        if resposta_aluno.status_code != 200:
            return jsonify({"erro": f"Aluno com ID {aluno_id} não encontrado."}), 404
        
        nota.aluno_id = aluno_id

    # Atualizar atividade_id (local)
    if "atividade_id" in dados:
        try:
            atividade_id = int(dados["atividade_id"])
        except ValueError:
            return jsonify({"erro": "O ID da atividade deve ser numérico."}), 400
        
        atividade = Atividade.query.get(atividade_id)
        if not atividade:
            return jsonify({"erro": f"Atividade com ID {atividade_id} não encontrada."}), 404
        
        nota.atividade_id = atividade_id

    db.session.commit()
    return jsonify({"mensagem": "Nota atualizada com sucesso!"}), 200

@nota_bp.route('/notas/<int:id_nota>', methods=['DELETE'])
def deletar_nota(id_nota):
    nota = Nota.query.get(id_nota)
    if not nota:
        return jsonify({"mensagem": "Nota não encontrada."}), 404
    db.session.delete(nota)
    db.session.commit()
    return jsonify({"mensagem": "Nota deletada com sucesso!"}), 200
