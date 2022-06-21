from flask import Flask, request, jsonify
from clasificadorCNN import clasificarImagen


import utils.transport
import utils.session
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
    models = data["models"]
    images = data["images"]

    resultados = []
    for m in models:
        predictions = []
        for img in images:
            p = {
                "class": clasificarImagen(img["content"], m, True),
                "id_image": img["id"]
            }
            predictions.append(p)

        resultado = {
            "model_id": m,
            "results": predictions
        }
        resultados.append(resultado)

    response = {
        "state": "success",
        "message": "Predictions made satisfactorily",
        "results": resultados
    }

    return jsonify(response)


if __name__ == '__main__':
    app.run(debug=True)
