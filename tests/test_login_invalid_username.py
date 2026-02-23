from selenium.webdriver.common.by import By
from utils.helpers import click, type_text, get_text
from utils.config import BASE_URL, INVALID_USER, VALID_PASS

def test_login_invalid_username(driver):
    driver.get(BASE_URL)

    type_text(driver, (By.ID, "username"), INVALID_USER)
    type_text(driver, (By.ID, "password"), VALID_PASS)
    click(driver, (By.CSS_SELECTOR, "button[type='submit']"))

    message = get_text(driver, (By.ID, "flash"))
    assert "Your username is invalid!" in message