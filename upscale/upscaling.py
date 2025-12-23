import datetime
import os

import cv2
from cv2 import dnn_superres


class Upscaler:
    _instance = None
    _model_loaded = False

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self):
        if self._model_loaded:
            return  # Уже инициализирован

        self.scaler = dnn_superres.DnnSuperResImpl_create()
        self.model_path = os.path.join(os.path.dirname(__file__), 'EDSR_x2.pb')

        self.scaler.readModel(self.model_path)
        self.scaler.setModel("edsr", 2)

        self._model_loaded = True
        print(f"Модель {self.model_path} загружена единожды.")

    def upscale(self, input_path: str, output_path: str) -> None:

        print("Идет обработка фотографии...")
        start = datetime.datetime.now()

        image = cv2.imread(input_path)
        if image is None:
            raise FileNotFoundError(f"Не удалось загрузить изображение: {input_path}")

        result = self.scaler.upsample(image)
        cv2.imwrite(output_path, result)

        end = datetime.datetime.now()
        print(f"Выполнено! Время обработки - {end - start}")

    def upscale_from_bytes(self, image_bytes: bytes):
        print("Идет обработка фотографии...")
        start = datetime.datetime.now()
        import numpy as np
        nparr = np.frombuffer(image_bytes, np.uint8)
        image = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
        if image is None:
            raise ValueError("Не удалось декодировать изображение")
        result = self.scaler.upsample(image)
        success, encoded_image = cv2.imencode('.png', result)
        if not success:
            raise ValueError("Не удалось закодировать результат")
        end = datetime.datetime.now()
        print(f"Выполнено! Время обработки - {end - start}")
        return encoded_image.tobytes()


_upscaler = Upscaler()

def upscale(input_path: str, output_path: str, model_path: str = 'EDSR_x2.pb') -> None:
    _upscaler.upscale(input_path, output_path)


def example():
    upscale('lama_300px.png', 'lama_600px.png')


if __name__ == '__main__':
    example()
