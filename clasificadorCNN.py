from Prediction import Prediccion
from procesadorBase64 import b64_to_img


def clasificarImagen(img_b64, modelo, nombreClase=False):
    clases = [0, 1, 2, 3, 4]

    if nombreClase:
        clases = ["Llave puerta", "Tijeras",
                  "Máquina de afeitar", "Bisturí", "Cepillo de dientes"]

    image = b64_to_img(img_b64)

    ancho = alto = 128
    miModeloCNN = Prediccion(f"models/{modelo}.h5", ancho, alto)
    index = miModeloCNN.predecir(image)

    return clases[index]
