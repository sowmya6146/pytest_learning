from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import pytest

def test_explicit_wait():
    driver = webdriver.Chrome()
    driver.get("https://www.google.com")

    wait = WebDriverWait(driver,  10)

    search_box = wait.until(
        EC.presence_of_element_located((By.NAME, "q"))
    )

    search_box.send_keys("Selenium Python")
    search_box.submit()

    assert "Selenium+Python" in driver.current_url or "sorry" in driver.current_url
    print("URL:", driver.current_url)

    driver.quit()

