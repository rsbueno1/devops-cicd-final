import os
from flask import Flask, jsonify

app = Flask(__name__)


def get_greeting(name: str = "Mundo") -> str:
    clean_name = name.strip() if name and name.strip() else "Mundo"
    return f"Hola {clean_name} desde DevOps CI/CD!"


@app.route("/")
def home():
    return jsonify({"message": get_greeting(), "status": "ok"}), 200


@app.route("/salud/<nombre>")
def greet_name(nombre: str):
    return jsonify({"message": get_greeting(nombre), "status": "ok"}), 200


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
