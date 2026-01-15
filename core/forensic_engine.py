import os
from datetime import datetime
from multiprocessing import current_process

class ForensicEngine:
    def __init__(self, driver, run_id):
        self.driver = driver

        worker = current_process().name.replace("MainProcess", "master")
        self.base = f"reports/{run_id}/{worker}/artifacts"

        os.makedirs(self.base, exist_ok=True)

    def capture(self, step_name):
        ts = datetime.now().strftime("%H%M%S")
        fname = f"{step_name}_{ts}.png".replace(" ", "_")
        path = os.path.join(self.base, fname)
        self.driver.save_screenshot(path)
        return path