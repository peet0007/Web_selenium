import multiprocessing
import subprocess
from datetime import datetime
import os
from core.coverage_analyzer import CoverageAnalyzer
from core.feature_generator import FeatureGenerator
from core.feature_repo_writer import FeatureRepoWriter


if __name__ == "__main__":
    workers = max(2, multiprocessing.cpu_count() - 1)
    ts = datetime.now().strftime("%Y%m%d_%H%M%S")

    os.makedirs("reports", exist_ok=True)
    os.environ["REPORT_FILE"] = f"reports/AutomationReport_{ts}.html"

    print(f"Grid booting with {workers} workers")
    subprocess.run(["pytest", "-n", str(workers), "tests/test_bdd_runner.py"])
    missing = CoverageAnalyzer().find_missing()
    for src, action, dest in missing:
        code = FeatureGenerator.generate(src, action, dest)
        FeatureRepoWriter.write(src, code)
