class PageObjectGenerator:

    @staticmethod
    def generate(model):
        name = model["page"]
        lines = [
            "from core.healable_element import HealableElement",
            "",
            f"class {name}:",
            "    def __init__(self, driver):",
            "        self.driver = driver",
        ]

        for field, xp in model["fields"]:
            lines.append(f'        self.{field} = HealableElement(driver, "{name.lower()}.{field}", "{xp}")')

        return "\n".join(lines)