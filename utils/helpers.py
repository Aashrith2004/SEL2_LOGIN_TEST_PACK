import os
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

SCREENSHOT_PATH = "reports/screenshots/"

def ensure_screenshot_folder():
    if not os.path.exists(SCREENSHOT_PATH):
        os.makedirs(SCREENSHOT_PATH)

def take_screenshot(driver, name):
    ensure_screenshot_folder()
    driver.save_screenshot(f"{SCREENSHOT_PATH}{name}.png")

def wait_for_element(driver, locator, timeout=10):
    try:
        return WebDriverWait(driver, timeout).until(
            EC.presence_of_element_located(locator)
        )
    except Exception:
        take_screenshot(driver, "wait_failure")
        raise

def click(driver, locator):
    try:
        wait_for_element(driver, locator).click()
    except Exception:
        take_screenshot(driver, "click_failure")
        raise

def type_text(driver, locator, text):
    try:
        element = wait_for_element(driver, locator)
        element.clear()
        element.send_keys(text)
    except Exception:
        take_screenshot(driver, "type_failure")
        raise

def get_text(driver, locator):
    try:
        return wait_for_element(driver, locator).text
    except Exception:
        take_screenshot(driver, "gettext_failure")
        raise