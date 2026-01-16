from core.page_intent_parser import PageIntentParser
from core.page_object_generator import PageObjectGenerator
from core.page_repo_writer import PageRepoWriter
from core.step_synthesizer import StepSynthesizer
from core.repo_patcher import RepoPatcher
from core.html_reporter import HtmlReporter
from core.driver_factory import DriverFactory
from core.flow_repair_engine import FlowRepairEngine
from core.ci_guardian import CIGuardian





def before_all(context):
    context.reporter = HtmlReporter()
    context.metrics = {
    "flows_exercised": 0,
    "flows_broken": 0,
    "flows_rerouted": 0
}

def before_scenario(context, _scenario):
    context.driver = DriverFactory.get_driver()

def after_step(context, step):
    # Always log step result
    context.reporter.log_step(step.name, step.status)

    # Take screenshot only if step failed
    if step.status == "failed":
        import base64
        png = context.driver.get_screenshot_as_png()
        encoded = base64.b64encode(png).decode("utf-8")
        context.reporter.attach_screenshot(step.name, encoded)

    # Existing flow repair logic (keep this)
    if step.status == "failed" and hasattr(context, "current_page"):
        repairer = FlowRepairEngine()
        action, next_page = repairer.repair(
            context.current_page,
            getattr(context, "expected_page", None),
            context.driver
        )

        if action:
            context.next_page = next_page
            repairer.learn(context.current_page, action, next_page)

def after_feature(context, feature):
    context.reporter.log_feature(feature.name)

def after_scenario(context, _scenario):
    context.driver.quit()

def after_all(context):
    context.reporter.close()
    guardian = CIGuardian()
    verdict, risk = guardian.evaluate(context.metrics)
    print(f"CI GUARDIAN VERDICT: {verdict} | RISK SCORE: {round(risk, 3)}")

def after_step(context, step):
    if step.status == "undefined":
        code = StepSynthesizer.synthesize(step.name)
        if code:
            RepoPatcher.patch(code)
    if step.status == "passed":
        context.metrics["flows_exercised"] += 1
    elif step.status == "failed":
        context.metrics["flows_broken"] += 1
    elif hasattr(context, "next_page"):
        context.metrics["flows_rerouted"] += 1
    if step.status == "failed":
        context.reporter.record_retry(step.name)

def after_scenario(context, scenario):
    # If a new page name is encountered, auto-generate POM
    if hasattr(context, "next_page"):
        model = PageIntentParser.infer(context.next_page, context.driver)
        code = PageObjectGenerator.generate(model)
        PageRepoWriter.write(context.next_page, code)

def before_step(context, step):
    context.reporter.start_step(step.name)