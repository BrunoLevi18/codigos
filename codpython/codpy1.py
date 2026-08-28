from flask import Flask, jsonify
from datetime import datetime


app = Flask(__name__)


dinossauros = [
    {
        "nome": "Tyrannosaurus rex",
        "tipo": "Carnívoro",
        "periodo": "Cretáceo"
    },
    {
        "nome": "Triceratops",
        "tipo": "Herbívoro",
        "periodo": "Cretáceo"
    },
    {
        "nome": "Velociraptor",
        "tipo": "Carnívoro",
        "periodo": "Cretáceo"
    }
]


@app.route("/")
def inicio():
    return """
    <h1>Servidor DinoWorld funcionando!</h1>
    <p>O Python está funcionando corretamente.</p>
    <p>Acesse <a href="/api/dinossauros">/api/dinossauros</a>
    para visualizar os dados.</p>
    """


@app.route("/api/dinossauros")
def listar_dinossauros():

    return jsonify({
        "quantidade": len(dinossauros),
        "dinossauros": dinossauros
    })


@app.route("/api/status")
def status():

    return jsonify({
        "status": "online",
        "projeto": "DinoWorld",
        "servidor": "Flask",
        "data": datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    })


if __name__ == "__main__":

    print("=" * 45)
    print("🦖 DINOWORLD")
    print("=" * 45)
    print("Servidor iniciado!")
    print("Acesse: http://127.0.0.1:5000")
    print("=" * 45)

    app.run(
        debug=True,
        host="127.0.0.1",
        port=5000
    )