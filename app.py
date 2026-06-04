from flask import Flask, jsonify, render_template, request

from voucher_logic import (
    generate_voucher,
    validate_voucher,
    voucher_database
)

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("voucher_game_system_gui.html")

@app.route("/generate")
def generate():
    voucher = generate_voucher()

    return jsonify({"voucher": voucher})

@app.route("/validate", methods=["POST"])
def validate():
    data = request.get_json()
    code = data["code"]
    result = validate_voucher(code)

    return jsonify({"result": result})

@app.route("/database")
def database():
    return jsonify(voucher_database)

if __name__ == "__main__":
    app.run(debug=True)