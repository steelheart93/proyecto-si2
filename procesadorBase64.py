import cv2
import base64
import numpy as np

from io import BytesIO
from PIL import Image


def b64_to_img(base64_string):
    sbuf = BytesIO()
    sbuf.write(base64.b64decode(base64_string))
    pimg = Image.open(sbuf)
    return cv2.cvtColor(np.array(pimg), cv2.COLOR_RGB2BGR)


def jpg_to_b64(image):
    _, buffer = cv2.imencode('.jpg', image)
    return base64.b64encode(buffer)
