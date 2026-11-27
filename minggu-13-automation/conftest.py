import os
import pytest
from dotenv import load_dotenv
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

load_dotenv()

def pytest_addoption(parser):
    parser.addoption(
        "--headless",
        action="store_true",
        default=False,
        help="Jalankan browser dalam mode headless",
    )

@pytest.fixture
def driver(request):
    headless_cli = request.config.getoption("--headless")
    headless_env = os.getenv("HEADLESS", "false").strip().lower() == "true"
    is_headless = headless_cli or headless_env

    options = Options()
    if is_headless:
        options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1920,1080")

    browser = webdriver.Chrome(options=options)
    yield browser
    browser.quit()