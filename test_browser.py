from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
import pytest

def test_openbrowser():
    driver = webdriver.Chrome()
    driver.get("https://devshop.youcloudpay.com/")

    title = driver.title
    print("page title:",title)

    assert "YouShop" in title

    driver.quit()