import allure
import pytest
from pages.message_page import MessagePage
from data import TEST_DATA  # Импортируем тестовые данные


@allure.feature("UI: Отправка сообщений")
class TestUIMessages:

    @pytest.fixture(autouse=True)
    def setup(self, authorized_driver):
        """Подготовка тестового окружения."""
        self.driver = authorized_driver
        self.page = MessagePage(self.driver)

    @allure.story("Отправка текстового сообщения")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.ui
    def test_send_text(self):
        """
        Тест: отправка простого текстового сообщения.

        Шаги:
        1. Открыть диалог с пользователем
        2. Ввести текст сообщения
        3. Нажать кнопку отправки
        4. Проверить, что сообщение появилось в чате
        """
        message = TEST_DATA["test_message"].format(index=1)

        self.page.open_dialog(TEST_DATA["user_id"])
        self.page.input_message(message)
        self.page.send_message()

        assert self.page.is_message_sent(), "Сообщение не было отправлено"

    @allure.story("Отправка сообщения с эмодзи")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.ui
    def test_send_emoji(self):
        """
        Тест: отправка сообщения с эмодзи.

        Проверяет корректность отображения эмодзи в интерфейсе.
        """
        message = f"{TEST_DATA['test_message'].format(index=2)} 😊🚀"

        self.page.open_dialog(TEST_DATA["user_id"])
        self.page.input_message(message)
        self.page.send_message()

        assert self.page.is_message_sent(), "Сообщение с эмодзи не отправлено"

    @allure.story("Отправка длинного сообщения")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.ui
    def test_send_long_message(self):
        """
        Тест: отправка длинного сообщения (более 1000 символов).

        Проверяет обработку длинных текстов интерфейсом.
        """
        long_message = TEST_DATA["test_message"].format(index=3) * 50

        self.page.open_dialog(TEST_DATA["user_id"])
        self.page.input_message(long_message)
        self.page.send_message()

        assert self.page.is_message_sent(), "Длинное сообщение не отправлено"

    @allure.story("Отправка сообщения с форматированием")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.ui
    def test_send_formatted_message(self):
        """
        Тест: отправка сообщения с HTML-форматированием (жирный, курсив).

        Проверяет, как интерфейс обрабатывает форматированный текст.
        """
        formatted_message = (
            f"<b>{TEST_DATA['test_message'].format(index=4)}</b> "
            f"<i>(жирный и курсив)</i>"
        )

        self.page.open_dialog(TEST_DATA["user_id"])
        self.page.input_message(formatted_message)
        self.page.send_message()

        assert self.page.is_message_sent(
        ), "Форматированное сообщение не отправлено"

    @allure.story("Повторная отправка сообщения")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.ui
    def test_resend_message(self):
        """
        Тест: повторная отправка уже отправленного сообщения.

        Проверяет поведение интерфейса при дублировании сообщений.
        """
        message = TEST_DATA["test_message"].format(index=5)

        self.page.open_dialog(TEST_DATA["user_id"])
        self.page.input_message(message)
        self.page.send_message()

        # Повторная отправка
        self.page.input_message(message)
        self.page.send_message()

        assert self.page.is_message_sent(), "Повторное сообщение не отправлено"
