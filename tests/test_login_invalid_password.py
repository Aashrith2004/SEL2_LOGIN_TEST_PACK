from selenium.webdriver.common.by import By
from utils.helpers import click, type_text, get_text
from utils.config import BASE_URL, VALID_USER, INVALID_PASS

def test_login_invalid_password(driver):
    driver.get(BASE_URL)

    type_text(driver, (By.ID, "username"), VALID_USER)
    type_text(driver, (By.ID, "password"), INVALID_PASS)
    click(driver, (By.CSS_SELECTOR, "button[type='submit']"))

    message = get_text(driver, (By.ID, "flash"))
    assert "Your password is invalid!" in message