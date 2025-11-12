#! ./bin/python3

import os
from flask import Flask, request

app = Flask(__name__)

@app.route("/")
def home():
    return "Ciao a tutti da Flask"

@app.route("/pagina1")
def pagina1():
    return "Ciao a tutti da Flask pagina1"

@app.route("/nome", methods=['POST'] )
def nome():
    nome = request.form.get('nome')
    return f"Ciao, {nome} "

@app.route("/json", methods=['POST'] )
def nome_json():
    dati = request.get_json()
    print(type(dati))
    print(dati)
    nome = dati.get('nome')
    eta = dati.get('eta')
    return f"Ciao, {nome} di eta {eta}"

#if __name__ == "__main__":
#    app.run(host="0.0.0.0", port=5000)
