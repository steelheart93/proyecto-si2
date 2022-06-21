import os
from pprint import pprint
from requests import post
from procesadorBase64 import jpg_to_b64
# from procesadorBase64 import b64_to_img


def enviar(models=["modelB"]):
    url = "http://localhost:5000/predict"
    print("Consultando:", url)

    paths = os.listdir('images')
    paths = list(map(lambda img: f'images/{img}', paths))
    # print(paths)

    images = []
    for i in range(0, len(paths)):
        img = {
            "id": f"{i+1}",
            "content": jpg_to_b64(paths[i]).decode("utf-8")
        }
        images.append(img)

    # Comprobar procesamiento en b64
    # print(images[0]["content"])
    # b64_to_img(images[0]["content"], True)

    data = {
        "id_client": "Cliente",
        "images": images,
        "models": models
    }

    try:
        response = post(url, json=data)

        if response.status_code == 200:
            pprint(response.json())
        else:
            print("Error en el envio:", response)
    except Exception as e:
        print("Error en el envio:", e)


# Descomentar para ejecutar directamente.
# enviar()
