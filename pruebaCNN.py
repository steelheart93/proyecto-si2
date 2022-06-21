import cv2
import numpy as np

from Prediction import Prediccion


def pruebaUnitaria(categoria, id, modelo):
    # categorias = [0, 1, 2, 3, 4]
    # categorias = list(map(lambda c: f'Clase {c}', categorias))

    categorias = ["Llave puerta", "Tijeras",
                  "Máquina de afeitar", "Bisturí", "Cepillo de dientes"]

    ancho = alto = 128
    miModeloCNN = Prediccion(f"models/{modelo}.h5", ancho, alto)

    imagen = cv2.imread(f"dataset/test/{categoria}/{categoria}_{id}.jpg")
    resultado = miModeloCNN.predecir(imagen)

    print("La imagen cargada es:", categorias[resultado])

    while True:
        cv2.imshow("Imagen de Prueba", imagen)
        k = cv2.waitKey(30) & 0xff
        if k == 27:
            break
    cv2.destroyAllWindows()


def obtenerClase(imagen, figuras, modelo):
    img = imagen.copy()
    clases = [0, 1, 2, 3, 4]

    ancho = alto = 128
    miModeloCNN = Prediccion(f"models/{modelo}.h5", ancho, alto)

    x, y, w, h = cv2.boundingRect(figuras[0])
    img = img[y:y+h, x:x+w]
    index = miModeloCNN.predecir(img)

    return clases[index]


def calcularAreas(figuras):
    areas = []
    for figuraActual in figuras:
        areas.append(cv2.contourArea(figuraActual))
    return areas


def capturarImagen(cam, modelo, auto=0):
    suma = 0
    acumulado = 0

    autoCont = 0
    video = cv2.VideoCapture(cam)

    while True:
        _, imagen = video.read()

        # Obtener la imagen en color gris.
        gray = cv2.cvtColor(imagen, cv2.COLOR_BGR2GRAY)

        # Bordear la imagen con los factores, min & max.
        min = 200
        max = 250
        edged = cv2.Canny(gray, min, max)

        # Dilatar imagen con un factor, size.
        size = 2
        kernel = np.ones((size, size), np.uint8)
        dilated = cv2.dilate(edged, kernel)

        # Detección de las figuras o contornos.
        contours, _ = cv2.findContours(
            dilated, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)

        # Ignorar contornos pequeños, factor de areaMin.
        areaMin = 2500
        areas = calcularAreas(contours)

        # Mostrar info
        mensaje = "La suma es " + str(suma)
        cv2.putText(imagen, mensaje, (10, 50),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 1, cv2.LINE_AA)

        mensaje = "Acumulado " + str(acumulado)
        cv2.putText(imagen, mensaje, (10, 100),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 1, cv2.LINE_AA)

        i = 0
        figuras = []
        for figura in contours:
            if areas[i] >= areaMin:
                # Busco figuras con 4 vertices, cartas.
                vertices = cv2.approxPolyDP(
                    figura, 0.05*cv2.arcLength(figura, True), True)

                # Las figuras se duplican por eso el 4.
                if len(vertices) == 4 and len(figuras) < 4:
                    cv2.drawContours(imagen, [figura], 0, (0, 0, 255), 2)
                    figuras.append(figura)
            i = i+1

        # Capturar tecla "p"
        k = cv2.waitKey(10) & 0xFF

        if k == 112:
            suma = obtenerClase(imagen, figuras, modelo)
            acumulado += suma
        if auto > 0:
            autoCont += 1
            if(autoCont >= auto):
                suma = obtenerClase(imagen, figuras, modelo)
                acumulado += suma
                autoCont = 0

        cv2.imshow("Imagen Procesada", imagen)

        # Capturar tecla ESC & SPACE
        k = cv2.waitKey(5) & 0xFF
        if k == 27:
            break
        elif k == 32:
            acumulado = 0

    video.release()
    cv2.destroyAllWindows()


# Main()
# cam = 1  # 0 Local & 1 DroidCam.
# capturarImagen(cam, "modeloC")

pruebaUnitaria(4, 5, "modeloC")
