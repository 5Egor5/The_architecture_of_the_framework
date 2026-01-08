"""Страница отправки сообщений."""
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class MessagePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    @allure.step("Открытие диалога с пользователем {user_id}")
    def open_dialog(self, user_id: int) -> None:
        """
        Открывает диалог с указанным пользователем.

        Args:
            user_id (int): ID пользователя
        """
        url = f"https://vk.com/im?sel={user_id}"
        self.driver.get(url)

    @allure.step("Ввод текста сообщения: {text}")
    def input_message(self, text: str) -> None:
        """
        Вводит текст в поле сообщения.

        Args:
            text (str): текст сообщения
        """
        input_field = self.wait.until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "div.im-editable"))
        )
        input_field.clear()
        input_field.send_keys(text)

    @allure.step("Отправка сообщения")
    def send_message(self) -> None:
        """Отправляет сообщение."""
        send_button = self.wait.until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "button.im-send-btn"))
        )
        send_button.click()

    @allure.step("Проверка отправки сообщения")
    def is_message_sent(self) -> bool:
        """
        Проверяет, что сообщение отправлено.

        Returns:
            bool: True, если сообщение видно в чате
        """
        try:
            self.wait.until(
                EC.visibility_of_element_located(
                    (By.CSS_SELECTOR, "div.im-mess--text")
                )
            )
            return True
        except:
            return False
