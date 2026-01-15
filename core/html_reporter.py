import os
import threading

class HtmlReporter:
    LOCK = threading.Lock()
    MASTER_PID = str(os.getppid())   # Parent = main run.py process

    def __init__(self):
        self.pid = str(os.getpid())
        self.path = os.getenv("REPORT_FILE")

        # Hard block: only the master parent process can write
        self.enabled = self.path and self.pid == HtmlReporter.MASTER_PID

        if self.enabled:
            with HtmlReporter.LOCK:
                self.f = open(self.path, "w", encoding="utf-8")
                self.f.write("<html><body><h1>Automation Execution Report</h1><hr>")

    def log_feature(self, name):
        if self.enabled:
            self.f.write(f"<h2>{name}</h2>")

    def log_step(self, step, status):
        if not self.enabled:
            return

        if hasattr(status, "name"):
            status = status.name

        self.f.write(f"<div>{step} — {status.upper()}</div>")

    def close(self):
        if self.enabled:
            self.f.write("</body></html>")
            self.f.close()
            print("Report generated:", self.path)