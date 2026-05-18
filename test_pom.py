from selenium import webdriver
from pages.google_page import GooglePage
import pytest

def test_google_search_pom():
    driver = webdriver.Chrome()

    google = GooglePage(driver)
    google.open()
    google.search("Selenium Python")

    url = google.get_url()
    print("URL:",url)

    assert "Selenium" in url or "sorry" in url

    driver.quit()
