import os
from datetime import datetime
import pytest

def pytest_configure(config):
    os.makedirs("reports", exist_ok=True)
    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    config.option.htmlpath = f"reports/AutomationReport_{ts}.html"
    config.option.self_contained_html = True


@pytest.fixture
def worker_id(request):
    if hasattr(request.config, "workerinput"):
        return int(request.config.workerinput["workerid"].replace("gw", ""))
    return 0   # non-parallel fallback

@pytest.fixture
def worker_count(request):
    if hasattr(request.config, "workerinput"):
        return request.config.workerinput["workercount"]
    return 1
