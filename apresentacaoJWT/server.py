import jwt
import datetime

from flask import Flask, jsonify, request
api = Flask(__name__)


USUARIOS = {
    "roberto" : "senha_segura",
}
CHAVE_SECRETA = " meu_gato_se_chama_boa_pergunta "


@api.route("/autorizar", methods=["POST"])
def autorizar():
    if "usuario" not in request.json:
        return jsonify(f"sem usuario"), 400
    
    if "senha" not in request.json:
        return jsonify(f"sem senha"), 400
    
    usuario = request.json["usuario"]
    senha = request.json["senha"]

    if usuario not in USUARIOS:
        return jsonify(f"Usuario nao existe"), 401
    
    if senha != USUARIOS[usuario]:
        return jsonify(f"senha incorreta."), 401


    payload = {
        "sub": usuario,
        "iat": datetime.datetime.now(datetime.timezone.utc),
        "exp": datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(minutes=30),
    }

    token = jwt.encode(payload, CHAVE_SECRETA, algorithm="HS256")

    return jsonify(token), 201




@api.route("/servico_secreto/<string:mensagem>", methods=["GET"])
def servico_secreto(mensagem):

    autorizacao = request.headers.get("Authorization")

    if not autorizacao:
        return jsonify(f"Sem autorizacao.."), 401
    
    try:
        token = autorizacao.split(" ")[1]
        conteudo = jwt.decode(token, CHAVE_SECRETA, algorithms=["HS256"])
        user = conteudo.get("sub")

    except:
        return jsonify(f"Token torto..."), 401


    return jsonify(mensagem[::-1]), 200




api.run(debug=True, ssl_context="adhoc")