import pytest
import os
from datetime import datetime

def pytest_configure(config):
    os.makedirs("reports", exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    config.option.htmlpath = f"reports/AutomationReport_{timestamp}.html"
    config.option.self_contained_html = True