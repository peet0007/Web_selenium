from core.healable_element import HealableElement
from core.intent_graph_engine import IntentGraphEngine
from core.semantic_engine import SemanticEngine
from core.visual_engine import VisualEngine
from core.digital_twin_engine import DigitalTwinEngine




class LoginPage:

    def __init__(self, driver):
        self.driver = driver
        self.username = HealableElement(driver, "login.username", "//input[@id='username']")
        self.password = HealableElement(driver, "login.password", "//input[@id='password']")
        self.submit   = HealableElement(driver, "login.submit",   "//button[@id='submit']")

    def load(self):
        self.driver.get("https://practicetestautomation.com/practice-test-login/")
        VisualEngine().perceive(self.driver, "LoginPage")
        DigitalTwinEngine().sync("LoginPage")


    def login(self, user, pwd):
        self.username.find().send_keys(user)
        self.password.find().send_keys(pwd)
        self.submit.find().click()

        # Declare flow context
        self.driver.context.current_page = "LoginPage"
        self.driver.context.expected_page = "DashboardPage"

        # Teach MCP
        IntentGraphEngine().learn_transition("LoginPage", "login(valid)", "DashboardPage")

