from flask import Flask, request, jsonify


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

    resultados = []

    data["models"]

    response = {
        "state": "success",
        "message": "Predictions made satisfactorily",
        "results": resultados
    }

    return jsonify(response)


if __name__ == '__main__':
    app.run(debug=True)
