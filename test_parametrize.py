import pytest
from pages.login_page import LoginPage

@pytest.mark.parametrize("username, password, expected", [
    ("tomsmith", "SuperSecretPassword!", "You logged into a secure area!"),
    ("wronguser", "wrongpassword", "Your username is invalid!"),
    ("tomsmith", "wrongpassword", "Your password is invalid!"),
])
def test_login_parametrize(driver, username, password, expected):
    login = LoginPage(driver)
    login.open()
    login.enter_username(username)
    login.enter_password(password)
    login.click_login()
    
    message = login.get_message()
    print(f"Username: {username} → Message: {message}")
    
    assert expected in message