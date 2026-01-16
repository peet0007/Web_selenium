from behave import given, when, then
from pages.login_page import LoginPage
import yaml

@given("user is on login page")
def step_open(context):
    context.page = LoginPage(context.driver)
    context.page.load()

@when("user logs in with valid credentials")
def step_login(context):
    data = yaml.safe_load(open("data/users.yaml"))
    user = data["valid_user"]
    context.current_page = "LoginPage"
    context.expected_page = "DashboardPage"
    context.page.login(user["username"], user["password"])

@then("user should see dashboard")
def step_verify(context):
    assert "logged-in-successfully" in context.driver.current_url
