from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import os

class DriverFactory:

    @staticmethod
    def get_driver(headless=False):
        options = webdriver.ChromeOptions()
        options.binary_location = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
        options.add_argument("--start-maximized")
        options.add_argument("--disable-notifications")
        options.add_argument("--disable-infobars")
        options.add_argument("--disable-extensions")
        options.add_argument("--remote-allow-origins=*")

        if headless:
            options.add_argument("--headless=new")

        raw_path = ChromeDriverManager().install()

        # 🔥 Fix webdriver-manager bug selecting wrong file
        if raw_path.endswith("THIRD_PARTY_NOTICES.chromedriver"):
            raw_path = raw_path.replace("THIRD_PARTY_NOTICES.chromedriver", "chromedriver.exe")

        return webdriver.Chrome(service=Service(raw_path), options=options)
