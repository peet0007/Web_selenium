import os
import threading
from datetime import datetime

class HtmlReporter:
    LOCK = threading.Lock()
    MASTER_PID = str(os.getppid())

    def __init__(self):
        self.pid = str(os.getpid())
        self.path = os.getenv("REPORT_FILE")

        self.pass_count = 0
        self.fail_count = 0
        self.retry_count = {}

        self.enabled = self.path and self.pid == HtmlReporter.MASTER_PID

        if self.enabled:
            with HtmlReporter.LOCK:
                self.f = open(self.path, "w", encoding="utf-8")
                self._write_header()

    def start_step(self, step):
        if self.enabled:
            from datetime import datetime
            self.start_times[step] = datetime.now()

    def _write_header(self):
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        self.f.write(f"""
        <html>
        <head>
        <title>Automation Report</title>

        <style>
            body {{
                font-family: Segoe UI;
                background: #0f172a;
                color: #e5e7eb;
                padding: 20px;
            }}

            .controls {{
                margin-bottom: 20px;
            }}

            .step {{
                margin: 6px 0;
                padding: 8px;
                border-radius: 6px;
                background: #111827;
            }}

            .pass {{ color: #22c55e; }}
            .fail {{ color: #ef4444; }}

            .chart {{
                margin-top: 20px;
            }}
        </style>

        <script>
        function showFailuresOnly() {{
            let steps = document.getElementsByClassName("step");
            for (let s of steps) {{
                if (!s.innerHTML.includes("FAILED"))
                    s.style.display = "none";
            }}
        }}

        function showAll() {{
            let steps = document.getElementsByClassName("step");
            for (let s of steps) {{
                s.style.display = "block";
            }}
        }}

        function expandAll() {{
            let d = document.getElementsByTagName("details");
            for (let x of d) x.open = true;
        }}

        function collapseAll() {{
            let d = document.getElementsByTagName("details");
            for (let x of d) x.open = false;
        }}
        </script>

        </head>

        <body>
        <h1>Automation Execution Report</h1>
        <div>Generated: {now}</div>

        <div class="controls">
            <button onclick="showFailuresOnly()">Show Only Failures</button>
            <button onclick="showAll()">Show All</button>
            <button onclick="expandAll()">Expand All</button>
            <button onclick="collapseAll()">Collapse All</button>
        </div>
        <hr>
        """)

    def log_feature(self, name):
        if self.enabled:
            self.f.write(f"<details open><summary><b>{name}</b></summary>")

    def log_step(self, step, status):
        if not self.enabled:
            return

        if hasattr(status, "name"):
            status = status.name

        css = "pass" if status.lower() == "passed" else "fail"

        if status.lower() == "passed":
            self.pass_count += 1
        else:
            self.fail_count += 1

        retries = self.retry_count.get(step, 0)

        self.f.write(f"""
        <div class="step">
            <span class="{css}">{status.upper()}</span> — {step}
            <span style="float:right">Retries: {retries}</span>
        </div>
        """)

    def attach_screenshot(self, step, base64_img):
        if self.enabled:
            self.f.write(f"""
            <div>
                <b>Screenshot:</b><br>
                <img src="data:image/png;base64,{base64_img}" 
                     style="max-width:900px"/>
            </div>
            """)

    def record_retry(self, step):
        self.retry_count[step] = self.retry_count.get(step, 0) + 1

    def _draw_chart(self):
        total = self.pass_count + self.fail_count
        if total == 0:
            return

        pass_p = round((self.pass_count / total) * 100)
        fail_p = round((self.fail_count / total) * 100)

        self.f.write(f"""
        <div class="chart">
            <h3>Execution Summary</h3>
            <div>Passed: {self.pass_count} ({pass_p}%)</div>
            <div>Failed: {self.fail_count} ({fail_p}%)</div>
        </div>
        """)

    def close(self):
        if self.enabled:
            self._draw_chart()
            self.f.write("</details></body></html>")
            self.f.close()
            print("Report generated:", self.path)
