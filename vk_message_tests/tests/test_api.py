"""API-тесты отправки сообщений (текст, фото, видео, аудио)."""
import allure
import pytest
import os
from helpers.api_client import VKApiClient
from data.test_data import TEST_DATA


@allure.feature("API: Отправка сообщений")
class TestAPIMessages:

    @pytest.fixture(autouse=True)
    def setup(self, api_client):
        """Подготовка тестового окружения."""
        self.api_client = api_client

    @allure.story("Отправка текстового сообщения через API")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.api
    def test_send_text_api(self):
        """
        Тест: отправка текстового сообщения через API.

        Проверяет базовый функционал отправки текста.

        Steps:
        1. Формируем текст сообщения
        2. Отправляем через API
        3. Проверяем ответ

        Expected result:
        - Успешный ответ от API
        - Возвращён ID отправленного сообщения
        """
        message = TEST_DATA["test_message"].format(index=1)
        response = self.api_client.send_message(message)

        assert "response" in response, f"Ошибка отправки сообщения: {response}"
        assert isinstance(response["response"], int), "Ответ должен содержать ID сообщения"
        assert response["response"] > 0, "ID сообщения должен быть положительным"

    @allure.story("Отправка фото через API")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.api
    def test_send_photo_api(self):
        """
        Тест: отправка фото через API.

        Проверяет полный цикл: загрузка на сервер + отправка в сообщении.

        Steps:
        1. Проверяем наличие файла
        2. Загружаем фото на сервер ВК
        3. Отправляем сообщение с прикреплённым фото
        4. Проверяем результат

        Expected result:
        - Фото успешно загружено
        - Сообщение отправлено с прикреплённым фото
        """
        if not os.path.exists(TEST_DATA["image_path"]):
            pytest.skip(f"Файл изображения не найден: {TEST_DATA['image_path']}")

        response = self.api_client.send_photo(TEST_DATA["image_path"])

        assert "response" in response, f"Ошибка отправки фото: {response}"
        assert isinstance(response["response"], int), "Ответ должен содержать ID сообщения"
        assert response["response"] > 0, "ID сообщения должен быть положительным"

    @allure.story("Отправка видео через API")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.api
    def test_send_video_api(self):
        """
        Тест: отправка видео через API.

        Проверяет отправку видео по идентификатору.

        Note:
        Для теста требуется валидный идентификатор видео ВКонтакте
        в формате 'video{owner_id}_{video_id}'

        Steps:
        1. Формируем идентификатор видео
        2. Отправляем сообщение с видео
        3. Проверяем результат

        Expected result:
        - Сообщение успешно отправлено
        - Возвращён ID сообщения
        """
        # Пример формата: video123456789_456239017
        video_id = "video-123456789_456239017"  # Заменить на актуальный ID

        response = self.api_client.send_video(video_id)

        assert "response" in response, f"Ошибка отправки видео: {response}"
        assert isinstance(response["response"], int), "Ответ должен содержать ID сообщения"
        assert response["response"] > 0, "ID сообщения должен быть положительным"

    @allure.story("Отправка аудио через API")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.api
    def test_send_audio_api(self):
        """
        Тест: отправка аудио через API.

        Проверяет отправку аудио по идентификатору.

        Note:
        Для теста требуется валидный идентификатор аудио ВКонтакте
        в формате 'audio{owner_id}_{audio_id}'

        Steps:
        1. Формируем идентификатор аудио
        2. Отправляем сообщение с аудио
        3. Проверяем результат

        Expected result:
        - Сообщение успешно отправлено
        - Возвращён ID сообщения
        """
        # Пример формата: audio123456789_456239018
        audio_id = "audio-123456789_456239018"  # Заменить на актуальный ID

        response = self.api_client.send_audio(audio_id)

        assert "response" in response, f"Ошибка отправки аудио: {response}"
        assert isinstance(response["response"], int), "Ответ должен содержать ID сообщения"
        assert response["response"] > 0, "ID сообщения должен быть положительным"

    @allure.story("Комплексная отправка медиа через API")
    @allure.severity(allure.severity_level.MAJOR)
    @pytest.mark.api
    def test_send_multiple_media_api(self):
        """
        Тест: отправка нескольких типов медиа в одном сообщении.

        Проверяет возможность прикрепления разных типов файлов к одному сообщению.

        Steps:
        1. Загружаем фото
        2. Формируем список вложений
        3. Отправляем сообщение со всеми вложениями
        4. Проверяем результат

        Expected result:
        - Все медиа успешно прикреплены
        - Сообщение отправлено
        - Возвращён ID сообщения
        """
        if not os.path.exists(TEST_DATA["image_path"]):
            pytest.skip(f"Файл изображения не найден: {TEST_DATA['image_path']}")

        # 1. Загружаем фото и получаем attachment
        photo_response = self.api_client.upload_photo(TEST_DATA["image_path"])
        assert photo_response, "Не удалось загрузить фото"

        # 2. Формируем список вложений
        attachments = [
            f"{photo_response['type']}{photo_response['id']}"
        ]

        # Для видео и аудио нужны актуальные ID
        # attachments.append("video-123456789_456239017")
        # attachments.append("audio-123456789_456239018")

        # 3. Отправляем сообщение со вложениями
        params = {
            "user_id": TEST_DATA["user_id"],
            "message": TEST_DATA["test_message"].format(index=5),
            "attachment": ",".join(attachments)
        }

        response = self.api_client._request("messages.send", params)

        assert "response" in response, f"Ошибка отправки комплексного сообщения: {response}"
        assert isinstance(response["response"], int), "Ответ должен содержать ID сообщения"
        assert response["response"] > 0, "ID сообщения должен быть положительным"
