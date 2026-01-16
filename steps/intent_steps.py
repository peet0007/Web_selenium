from behave import given, when, then
from pages.login_page import LoginPage
from core.mcp_exceptions import UnknownPageError




PAGE_MAP = {
    "LoginPage": LoginPage
}

@given("MCP user is on {page}")
def mcp_go_to_page(context, page):
    page_cls = PAGE_MAP.get(page)
    if not page_cls:
        raise UnknownPageError(f"Unknown page: {page}")
    context.page = page_cls(context.driver)
    context.page.load()

@when("MCP {action}")
def mcp_do_action(context, action):
    if action == "login(valid)":
        context.page.login("student", "Password123")

@then("MCP user should be on {page}")
def mcp_verify_page(context, page):
    expected = {
    "dashboardpage": "logged-in-successfully"
    }

    target = expected.get(page.lower(), page.lower())

    assert target in context.driver.current_url.lower()

