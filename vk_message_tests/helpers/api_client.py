"""Клиент для API ВКонтакте."""
import requests
import os

class VKApiClient:
    def __init__(self, access_token: str, user_id: int):
        self.access_token = access_token
        self.user_id = user_id
        self.base_url = "https://api.vk.com/method"

    def _request(self, method: str, params: dict) -> dict:
        """Базовый метод запроса к API."""
        params.update({
            "access_token": self.access_token,
            "v": "5.131"
        })
        response = requests.post(
            f"{self.base_url}/{method}",
            data=params
        )
        return response.json()

    def send_message(self, message: str) -> dict:
        """Отправляет текстовое сообщение."""
        params = {
            "user_id": self.user_id,
            "message": message
        }
        return self._request("messages.send", params)

    def upload_photo(self, file_path: str) -> dict:
        """Загружает фото и возвращает attachment."""
        # Получаем сервер для загрузки
        upload_server = self._request(
            "photos.getMessagesUploadServer", {}
        )["response"]["upload_url"]

        # Загружаем файл
        with open(file_path, 'rb') as f:
            files = {'photo': f}
            response = requests.post(upload_Desktop, files=files).json()

        # Сохраняем фото
        save_response = self._request(
            "photos.saveMessagesPhoto",
            {
                "photo": response["photo"],
                "server": response["server"],
                "hash": response["hash"]
            }
        )
        photo = save_response["response"][0]
        return {"type": "photo", "id": photo["id"]}

    def send_photo(self, photo_path: str) -> dict:
        """Отправляет фото."""
        photo = self.upload_photo(photo_path)
        params = {
            "user_id": self.user_id,
            "attachment": f"{photo['type']}{photo['id']}"
        }
        return self._request("messages.send", params)

    def send_video(self, video_url: str) -> dict:
        """Отправляет видео по URL."""
        params = {
            "user_id": self.user_id,
            "attachment": video_url
        }
        return self._request("messages.send", params)

    def send_audio(self, audio_url: str) -> dict:
        """Отправляет аудио по URL."""
        params = {
            "user_id": self.user_id,
            "attachment": audio_url
        }
        return self._request("messages.send", params)

    def get_messages(self) -> dict:
        """Получает последние сообщения."""
        params = {"out": 0, "count": 10}
        return self._request("messages.get", params)

    def delete_messages(self, message_ids: list) -> dict:
        """Удаляет сообщения."""
        params = {
            "message_ids": ",".join(map(str, message_ids)),
            "delete_for_all": 1
        }
        return self._request("messages.delete", params)
