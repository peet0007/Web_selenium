# 🧠 Enterprise Automation Platform

## Owner

**Arpit**

---

## Overview

This repository contains a fully functional, enterprise-grade UI automation platform built using Python, Selenium, Behave (BDD), and PyTest.

The framework is designed to be:

- Scalable
- Intelligent
- Parallelizable
- Self-healing
- CI/CD ready
- Reporting-rich
- Extensible for AI-driven automation

This is NOT a toy framework. It is built with real-world production automation needs in mind.

---

# 🎯 Core Goals

- Provide stable and maintainable UI automation
- Enable BDD-style test development
- Execute tests in parallel
- Generate rich offline HTML reports
- Auto-heal broken locators
- Introduce AI-powered MCP automation intelligence
- Minimize manual maintenance overhead

---

# 🛠 Locked Tech Stack

| Layer              | Technology                 |
| ------------------ | -------------------------- |
| Language           | Python 3.x                 |
| Automation         | Selenium 4                 |
| BDD                | Behave                     |
| Test Runner        | PyTest                     |
| Parallel Execution | pytest-xdist               |
| Reporting          | Custom Offline HTML Engine |
| Browser            | Google Chrome              |
| AI Layer           | MCP-based Custom Engine    |
| Healing            | DOM + Visual Intelligence  |
| OS                 | Windows / Cross-platform   |

---

# 📁 Repository Structure

Web_selenium/
│
├── core/
│ ├── driver_factory.py
│ ├── html_reporter.py
│ ├── healing_engine.py
│ ├── visual_engine.py
│ ├── intent_graph.py
│ └── flow_repair.py
│
├── features/
│ ├── login.feature
│ └── auto_loginpage.feature
│
├── steps/
│ ├── login_steps.py
│ └── intent_steps.py
│
├── pages/
│ └── login_page.py
│
├── data/
│ └── users.yaml
│
├── tests/
│ └── test_bdd_runner.py
│
├── reports/
│
├── environment.py
├── run.py
└── requirements.txt

---

# 🚀 How to Run

### Install dependencies

```bash
pip install -r requirements.txt
'''
'''
Execute full test suite
python run.py

Run single feature
behave features/login.feature
'''


Flow Diagram
run.py
  ↓
PyTest parallel execution
  ↓
test_bdd_runner.py
  ↓
Behave BDD engine
  ↓
Selenium automation
  ↓
Custom HtmlReporter
  ↓
Single Offline HTML Report


# ---------------------------------------------------------------------

🧪 BDD Automation Layer

Feature: Demo Login

Scenario: Valid login
  Given user is on login page
  When user logs in with valid credentials
  Then user should see dashboard

Test data is externalized in data/users.yaml
Step definitions are in steps/
Page objects are in pages/

# ---------------------------------------------------------------------

⚡ Parallel Execution

The framework supports distributed execution using pytest-xdist.

Features are automatically sharded

Executed across multiple CPU cores

Results consolidated into a single report

No additional configuration required.

# ---------------------------------------------------------------------


📊 Custom Reporting Engine

A completely custom HTML reporting engine was built from scratch.

Features

Single HTML file per run

No JSON files

No external libraries

Offline-friendly

Dark theme

Pass/Fail badges

Step duration

Embedded screenshots

Filters

Expand/Collapse sections

Retry count tracking

Screenshot Strategy

Screenshots are taken ONLY on failure

Images are embedded directly inside HTML

No separate PNG artifacts generated

# ---------------------------------------------------------------------

🛡 Self-Healing Engine

Implemented via:

core/healing_engine.py

Capabilities

Detect broken locators

Attempt alternative DOM strategies

Learn new selectors

Auto-repair failing tests

This minimizes maintenance when UI changes occur.

# ---------------------------------------------------------------------

🤖 MCP Automation Intelligence Layer

The platform includes an advanced AI-inspired automation reasoning layer.

Components

Intent Graph Engine

Auto Step Writer

Auto Page Writer

Flow Repair Engine

CI Guardian

Semantic UI Reasoning

What This Enables

Automatic feature generation

Automatic step implementation

Understanding app navigation

Self-correction of test flows

Predictive test behavior

👁 Visual Perception Engine

core/visual_engine.py

Used to reason about page structure by analyzing:

Buttons

Inputs

Icons

Images

DOM characteristics

This assists both healing and MCP reasoning.

🔧 Driver Management

core/driver_factory.py

Automatically resolves ChromeDriver

Handles version mismatches

Corporate-safe

Works across environments

🧩 Environment Hooks

environment.py manages:

Driver lifecycle

Reporting hooks

Screenshot capture

Flow repair

Retry tracking

Acts as the central orchestration layer.

# ---------------------------------------------------------------------

🐞 Debugging Guide
Common Commands

Run a single feature:

behave features/<feature>.feature


Run in debug mode:

python run.py


Check generated report:

reports/AutomationReport_<timestamp>.html

# ---------------------------------------------------------------------

📌 Extension Points

The framework can be extended to support:

Jenkins integration

Docker Selenium Grid

API automation module

Playwright-based sibling framework

Cloud execution

🧭 How to Add New Tests

Create a feature file under features/

Implement steps in steps/

Create page object in pages/

Use existing reporting and hooks

Run python run.py

No additional setup needed.

🚧 Current Limitations

Demo-site specific URL mappings

MCP auto-generated flows may need tuning

Visual engine currently DOM-based

All limitations are configurable and improvable.
```
