from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException
from core.healing_engine import HealingEngine

class HealableElement:
    def __init__(self, driver, key, xpath):
        self.driver = driver
        self.key = key
        self.xpath = xpath
        self.healer = HealingEngine()

    def find(self):
        try:
            el = self.driver.find_element(By.XPATH, self.xpath)
            self.healer.learn(self.key, self.xpath)
            return el
        except NoSuchElementException:
            healed = self.healer.heal(self.key, self.driver)
            if healed:
                self.xpath = healed
                return self.driver.find_element(By.XPATH, healed)
            raise