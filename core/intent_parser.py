import re

class IntentParser:
    @staticmethod
    def parse(step_text):
        t = step_text.lower()
        if "login" in t:
            return ("LoginPage", "login(valid)", "DashboardPage")
        return None