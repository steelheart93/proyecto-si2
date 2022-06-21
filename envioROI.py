import os
import shutil

import cv2
import numpy as np

from procesadorEnvios import enviar


def recortar(imagen, figura, id):
    img = imagen.copy()
    x, y, w, h = cv2.boundingRect(figura)

    # Verifico que el contorno no sea muy pequeño.
    if w > 128 and h > 128:
        # Creo una nueva imagen apartir de la copia
        new_img = img[y:y+h, x:x+w]

        # Guardo la imagen recortada
        os.makedirs('images', exist_ok=True)

        ruta = f'images/{id}.jpg'
        cv2.imwrite(f'images/{id}.jpg', new_img)
        print('Imagen guardada en:', ruta)
    else:
        print("La imagen a recortar es muy pequeña.")


def calcularAreas(figuras):
    areas = []
    for figuraActual in figuras:
        areas.append(cv2.contourArea(figuraActual))
    return areas


def capturarImagen(cam):
    id = 0  # Contador de capturas.
    video = cv2.VideoCapture(cam)

    shutil.rmtree('images', ignore_errors=True)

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
        areaMin = 30000
        areas = calcularAreas(contours)

        i = 0  # Recorrer contornos.
        for figura in contours:
            if areas[i] >= areaMin:
                # Coordenadas vértices.
                vertices = cv2.approxPolyDP(
                    figura, 0.05*cv2.arcLength(figura, True), True)

                if len(vertices) == 4:
                    # Dibujar contorno cuadrado o rectangular.
                    cv2.drawContours(imagen, [figura], 0, (0, 0, 255), 2)

                    # Capturar tecla "c"
                    k = cv2.waitKey(10) & 0xFF
                    if k == 99:
                        recortar(imagen, figura, id)
                        id += 1
            i = i+1
        cv2.imshow("Imagen Procesada", imagen)

        # Capturar tecla ESC
        k = cv2.waitKey(5) & 0xFF
        if k == 27:
            break
        elif k == 101:
            enviar(["modelA", "modelB", "modelC"])

    video.release()
    cv2.destroyAllWindows()


# Main()
cam = 1  # 0 Local & 1 DroidCam.
capturarImagen(cam)
