from selenium.webdriver.common.by import By
from utils.helpers import click, type_text, get_text
from utils.config import BASE_URL, VALID_USER, VALID_PASS

def test_login_valid(driver):
    driver.get(BASE_URL)

    type_text(driver, (By.ID, "username"), VALID_USER)
    type_text(driver, (By.ID, "password"), VALID_PASS)
    click(driver, (By.CSS_SELECTOR, "button[type='submit']"))

    message = get_text(driver, (By.ID, "flash"))
    assert "You logged into a secure area!" in message