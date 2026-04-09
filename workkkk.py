from flask import Flask, request, jsonify, send_from_directory
import json
import os

app = Flask(__name__)
FILE = "data.json"

if not os.path.exists(FILE):
    with open(FILE, "w") as f:
        json.dump({"vehiculos": [], "clientes": [], "ventas": []}, f)

def load():
    with open(FILE) as f:
        return json.load(f)

def save(data):
    with open(FILE, "w") as f:
        json.dump(data, f, indent=4)

@app.route("/data")
def get_data():
    return jsonify(load())

@app.route("/add/<tipo>", methods=["POST"])
def add(tipo):
    data = load()
    body = request.json

    if tipo in data:
        data[tipo].append(body)
        save(data)
        return jsonify({"ok": True})

    return jsonify({"error": "tipo inválido"})

@app.route("/")
def home():
    return send_from_directory(".", "index.html")

if __name__ == "__main__":
    app.run(debug=True)


