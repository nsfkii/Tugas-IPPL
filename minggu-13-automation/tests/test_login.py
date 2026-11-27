import os
from dotenv import load_dotenv
from pages.login_page import LoginPage

load_dotenv()

BASE_URL = os.getenv("BASE_URL")
TEST_USER = os.getenv("TEST_USER")
TEST_PASS = os.getenv("TEST_PASS")

def test_login_berhasil(driver):
    page = LoginPage(driver)
    page.open(BASE_URL)
    page.login(TEST_USER, TEST_PASS)
    assert "You logged into a secure area!" in page.get_flash_text()

def test_login_gagal_password_salah(driver):
    page = LoginPage(driver)
    page.open(BASE_URL)
    page.login(TEST_USER, "password_salah_123")
    assert "Your password is invalid!" in page.get_flash_text()