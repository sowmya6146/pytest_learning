import pytest
import openpyxl
from pages.login_page import LoginPage

def get_test_data():
    workbook = openpyxl.load_workbook("test_data.xlsx")
    sheet = workbook.active
    test_data = []
    
    for row in sheet.iter_rows(min_row=2, values_only=True):
        test_data.append(row)
    
    return test_data

@pytest.mark.parametrize("username, password, expected", get_test_data())
def test_login_data_driven(driver, username, password, expected):
    login = LoginPage(driver)
    login.open()
    login.enter_username(username)
    login.enter_password(password)
    login.click_login()
    
    message = login.get_message()
    print(f"Username: {username} → Message: {message}")
    
    assert expected in message