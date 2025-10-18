# conftest.py
import pytest
import shutil
import os
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager

# Define driver como global
driver = None
@pytest.fixture
def setup_teardown():
    global driver



    PROFILE_PATH = r"C:\temp\selenium_clean_profile"
    shutil.rmtree(PROFILE_PATH, ignore_errors=True)
    os.makedirs(PROFILE_PATH, exist_ok=True)

    options = Options()
    options.add_argument(f"--user-data-dir={PROFILE_PATH}")
    options.add_argument("--no-first-run")
    options.add_argument("--no-default-browser-check")
    options.add_argument("--disable-features=PasswordLeakDetection")
    options.add_argument("--disable-sync")
    options.add_argument("--incognito")

    prefs = {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False
    }
    options.add_experimental_option("prefs", prefs)

    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    driver.maximize_window()
    driver.get("https://www.saucedemo.com/v1/index.html")


    yield driver
    driver.quit()
