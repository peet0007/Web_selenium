import pytesseract
import json, os
from PIL import Image

class VisualEngine:
    PATH = "core/ui_visual_memory.json"

    def __init__(self):
        self.memory = json.load(open(self.PATH)) if os.path.exists(self.PATH) else {}

    def perceive(self, driver, page):
        png = f"reports/{page}.png"
        driver.save_screenshot(png)

        text = pytesseract.image_to_string(Image.open(png))
        self.memory[page] = text

        json.dump(self.memory, open(self.PATH,"w"), indent=2)
        return text
