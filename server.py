from flask import Flask
from flask import render_template
from flask import request
from flask import jsonify

from app.chatbot import responder
from app.database import (
    criar_tabela,
    inserir_dados_ficticios,
    banco_vazio
)

app = Flask(
    __name__,
    template_folder="web/templates",
    static_folder="web/static"
)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():

    mensagem = request.json.get("message")

    resposta = responder(mensagem)

    return jsonify({
        "response": resposta
    })

if __name__ == "__main__":

    criar_tabela()

    if banco_vazio():
        inserir_dados_ficticios()

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )