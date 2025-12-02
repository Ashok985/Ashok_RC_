import pytest
import os
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from pytest_html import extras
 
@pytest.fixture(scope="function")
def browser(request):
    """Initialize Chrome WebDriver."""
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.implicitly_wait(10)
    request.node.driver = driver
    yield driver
    driver.quit()
 
# Set report title
def pytest_html_report_title(report):
    report.title = "Physiciansweekly Automation Smoke Testing Report"
 
# Add metadata
def pytest_html_results_summary(prefix, summary, postfix):
    prefix.extend([
        ("Project Name", "Physician Weekly.com"),
        ("Tester", "Ashok Kumar")
    ])
 
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Attach screenshot and console logs to HTML report."""
    outcome = yield
    report = outcome.get_result()
 
    driver = getattr(item, "driver", None)
    if report.when == "call":
        # === Capture console output ===
        captured_logs = ""
        capmanager = item.config.pluginmanager.get_plugin("capturemanager")
        if capmanager:
            out, err = capmanager.read_global_capture()
            captured_logs = f"STDOUT:\n{out}\nSTDERR:\n{err}"
 
        # === Capture screenshot ===
        if driver:
            screenshot_dir = os.path.join(os.getcwd(), "screenshots")
            os.makedirs(screenshot_dir, exist_ok=True)
            screenshot_file = os.path.join(screenshot_dir, f"{item.name}.png")
            driver.save_screenshot(screenshot_file)
 
        # === Attach both to report ===
        if not hasattr(report, "extra"):
            report.extra = []
        if driver:
            report.extra.append(extras.image(screenshot_file, mime_type='image/png'))
        if captured_logs:
            report.extra.append(extras.text(captured_logs, name="Test Logs"))