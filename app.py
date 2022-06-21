from flask import Flask, request, url_for, redirect, jsonify

app = Flask(__name__)


@app.route('/')
def home():
    return jsonify({
        "bienvenida": "Hola te ayudaré a clasificar tus Implementos del Hogar.",
        "mensaje": "Por favor visita, '/predict' para comenzar."
    })


@app.route('/predict', methods=['POST'])
def predict():
    data = request.json
    return jsonify(data)


if __name__ == '__main__':
    app.run(debug=True)
