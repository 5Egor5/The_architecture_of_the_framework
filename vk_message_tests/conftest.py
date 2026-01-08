"""Конфигурация pytest."""
import json
import allure
import pytest
from selenium import webdriver
from helpers.api_client import VKApiClient
from config.settings import BASE_URL, DRIVER_PATH, TIMEOUT

# Загрузка тестовых данных
with open("data/test_data.json", "r", encoding="utf-8") as f:
    TEST_DATA = json.load(f)


@pytest.fixture(scope="session")
def api_client():
    """Фикстура для API-клиента."""
    return VKApiClient(
        access_token=TEST_DATA["access_token"],
        user_id=TEST_DATA["user_id"]
    )


@pytest.fixture(scope="session")
def driver():
    """Фикстура для WebDriver."""
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    driver = webdriver.Chrome(executable_path=DRIVER_PATH, options=options)
    driver.implicitly_wait(TIMEOUT)
    yield driver
    driver.quit()


@pytest.fixture(scope="function")
def authorized_driver(driver, api_client):
    """Фикстура для авторизованного драйвера."""
    driver.get(BASE_URL)
    driver.add_cookie({
        "name": "remixsid",
        "value": TEST_DATA["access_token"],
        "domain": "vk.com"
    })
    driver.refresh()
    return driver


# Маркеры для группировки тестов
def pytest_configure(config):
    config.addinivalue_line(
        "markers", "ui: тесты пользовательского интерфейса"
    )
    config.addinivalue_line(
        "markers", "api: тесты API"
    )
