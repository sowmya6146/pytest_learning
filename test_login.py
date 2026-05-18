from selenium import webdriver
from pages.login_page import LoginPage
import pytest

def test_valid_login(driver):
    driver = webdriver.Chrome()
    
    login = LoginPage(driver)
    login.open()
    login.enter_username("tomsmith")
    login.enter_password("SuperSecretPassword!")
    login.click_login()
    
    message = login.get_message()
    print("Message:", message)
    
    login.take_screenshot("valid_login.png")
    
    assert "You logged into a secure area!" in message
    
    driver.quit()

def test_invalid_login():
    driver = webdriver.Chrome()
    
    login = LoginPage(driver)
    login.open()
    login.enter_username("wronguser")
    login.enter_password("wrongpassword")
    login.click_login()
    
    message = login.get_message()
    print("Message:", message)
    
    login.take_screenshot("invalid_login.png")
    
    assert "Your username is invalid!" in message
    
    driver.quit()