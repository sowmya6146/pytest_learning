from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import pytest

def test_google_search():
    driver = webdriver.Chrome()
    driver.get("https://www.google.com/") 

    search_box = driver.find_element(By.NAME,"q")
    search_box.send_keys("Selenium Python")
    search_box.submit()

    time.sleep(2)

    print("URL:",driver.current_url)
    assert "Selenium+Python" in driver.title
   

    driver.quit()