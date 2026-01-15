import re

class PageIntentParser:
    @staticmethod
    def infer(page_name, driver):
        dom = driver.page_source.lower()

        fields = []
        if "password" in dom:
            fields.append(("password", "//input[contains(@type,'password')]"))
        if "username" in dom or "email" in dom:
            fields.append(("username", "//input[contains(@type,'text') or contains(@type,'email')]"))
        if "submit" in dom:
            fields.append(("submit", "//button"))

        return {
            "page": page_name,
            "fields": fields
        }