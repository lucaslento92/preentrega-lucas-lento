import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from pages.login_page import LoginPage
import pathlib
from datetime import datetime
import time

target = pathlib.Path("reports/screenshots")
target.mkdir(parents=True, exist_ok=True)

@pytest.fixture
def driver():
    # Configuración de Chrome
    options = webdriver.ChromeOptions()

    # Desactivar el administrador de contraseñas y el aviso de seguridad de Google
    prefs = {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False
    }
    options.add_experimental_option("prefs", prefs)

    # Opcional: abrir Chrome en modo incógnito (evita datos guardados previos)
    options.add_argument("--incognito")

    driver= webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    yield driver
    driver.quit()

@pytest.fixture
def login_in_driver(driver):
    LoginPage(driver).abrir_pagina()
    return driver

@pytest.fixture
def base_url():
    return "https://reqres.in/api/users"

@pytest.fixture
def api_key():
    return {"x-api-key": "reqres-free-v1"}

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when in ("setup", "call") and report.failed:
        driver = item.funcargs.get("driver",None)
        if driver:
            timestamp = datetime.now().strftime("%Y-%m-%d_%H:%M:%S")
            timestamp_unix = int(time.time())
            file_name = target / f"{report.when}_{item.name}_{timestamp_unix}.png"
            driver.save_screenshot(str(file_name))