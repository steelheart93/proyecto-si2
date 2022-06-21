from requests import post


def enviar():
    url = "http://localhost:5000/predict"
    data = {
        "id_client": "1",
        "images": [
            {
                "id": "1",
                "content": "Contenido en Base 64, imagen 1"
            },
            {
                "id": "2",
                "content": "Contenido en Base 64, imagen 2"
            }
        ],
        "models": ["1", "2"]
    }

    try:
        response = post(url, json=data)

        if response.status_code == 200:
            print(response.json())
        else:
            print("Error en el envio:", response)
    except Exception as e:
        print("Error en el envio:", e)


# Descomentar para ejecutar directamente.
enviar()
