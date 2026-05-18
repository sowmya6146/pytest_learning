from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class GooglePage:

    def __init__(self, driver):
        self.driver = driver
        self.url = "https://www.google.com"

    def open(self):
        self.driver.get(self.url)

    def search(self, keyword):
        wait = WebDriverWait(self.driver, 10)
        search_box = wait.until(
            EC.presence_of_element_located((By.NAME, "q"))
        )
        search_box.send_keys(keyword)
        search_box.submit()

    def get_url(self):
        return self.driver.current_url