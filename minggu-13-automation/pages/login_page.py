from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class LoginPage:
    USERNAME_INPUT = (By.ID, "username")
    PASSWORD_INPUT = (By.ID, "password")
    LOGIN_BUTTON = (By.CSS_SELECTOR, "button[type='submit']")
    FLASH_MESSAGE = (By.ID, "flash")

    def __init__(self, driver, timeout: int = 10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def open(self, base_url: str):
        self.driver.get(f"{base_url.rstrip('/')}/login")

    def login(self, username: str, password: str):
        user_el = self.wait.until(EC.visibility_of_element_located(self.USERNAME_INPUT))
        user_el.clear()
        user_el.send_keys(username)

        pass_el = self.driver.find_element(*self.PASSWORD_INPUT)
        pass_el.clear()
        pass_el.send_keys(password)

        self.driver.find_element(*self.LOGIN_BUTTON).click()

    def get_flash_text(self) -> str:
        flash_el = self.wait.until(EC.visibility_of_element_located(self.FLASH_MESSAGE))
        return flash_el.text