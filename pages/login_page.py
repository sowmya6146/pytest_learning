from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class LoginPage:

    def __init__(self, driver):
        self.driver = driver
        self.url = "https://the-internet.herokuapp.com/login"

    def open(self):
        self.driver.get(self.url)

    def enter_username(self, username):
        wait = WebDriverWait(self.driver, 10)
        user_box = wait.until(
            EC.presence_of_element_located((By.ID, "username"))
        )
        user_box.send_keys(username)

    def enter_password(self, password):
        pass_box = self.driver.find_element(By.ID, "password")
        pass_box.send_keys(password)

    def click_login(self):
        login_btn = self.driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
        login_btn.click()

    def get_message(self):
        wait = WebDriverWait(self.driver, 10)
        msg = wait.until(
            EC.presence_of_element_located((By.ID, "flash"))
        )
        return msg.text

    def take_screenshot(self, filename):
        self.driver.save_screenshot(filename)
        print(f"Screenshot saved: {filename}")