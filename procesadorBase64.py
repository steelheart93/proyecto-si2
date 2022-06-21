import cv2
import base64
import numpy as np

from io import BytesIO
from PIL import Image


def b64_to_img(base64_string, show_img=False):
    sbuf = BytesIO()
    sbuf.write(base64.b64decode(base64_string))
    pimg = Image.open(sbuf)
    image = cv2.cvtColor(np.array(pimg), cv2.COLOR_RGB2BGR)

    if show_img:
        while True:
            cv2.imshow("imagen", image)
            k = cv2.waitKey(30) & 0xff
            if k == 27:
                break
        cv2.destroyAllWindows()
    else:
        return image


def jpg_to_b64(img_path):
    image = cv2.imread(img_path)
    _, buffer = cv2.imencode('.jpg', image)
    return base64.b64encode(buffer)
