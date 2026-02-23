from selenium.webdriver.common.by import By
from utils.helpers import click, get_text
from utils.config import BASE_URL
import pytest
def test_login_empty_fields(driver):
    driver.get(BASE_URL)

    click(driver, (By.CSS_SELECTOR, "button[type='submit']"))

    message = get_text(driver, (By.ID, "flash"))
    assert "wrong text" in message.lower()