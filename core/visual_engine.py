import json, os

class VisualEngine:
    PATH = "core/ui_visual_memory.json"

    def __init__(self):
        self.memory = json.load(open(self.PATH)) if os.path.exists(self.PATH) else {}

    def analyze(self, driver, page):
        dom = driver.page_source.lower()

        visuals = {
            "has_icons": "<svg" in dom,
            "has_images": "<img" in dom,
            "has_buttons": "<button" in dom,
            "has_inputs": "<input" in dom,
            "length": len(dom)
        }

        self.memory[page] = visuals
        json.dump(self.memory, open(self.PATH, "w"), indent=2)
        return visuals