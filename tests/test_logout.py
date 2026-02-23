from selenium.webdriver.common.by import By
from utils.helpers import click, type_text, get_text
from utils.config import BASE_URL, VALID_USER, VALID_PASS

def test_logout(driver):
    driver.get(BASE_URL)

    type_text(driver, (By.ID, "username"), VALID_USER)
    type_text(driver, (By.ID, "password"), VALID_PASS)
    click(driver, (By.CSS_SELECTOR, "button[type='submit']"))

    click(driver, (By.CSS_SELECTOR, "a.button.secondary.radius"))

    message = get_text(driver, (By.ID, "flash"))
    assert "You logged out of the secure area!" in message