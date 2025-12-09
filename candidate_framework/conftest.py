import datetime
import pytest
import os
from utils.config_loader import config

ROOT_DIR = os.path.abspath(os.path.dirname(__file__))
REPORT_DIR = os.path.join(ROOT_DIR, "test_reports")


def pytest_configure(config):
    """Hook to add --html option for report generation"""
    global REPORT_DIR
    if not os.path.exists(REPORT_DIR):
        os.makedirs(REPORT_DIR)

    timestamp = datetime.datetime.now().strftime('%Y-%m-%d_%H-%M-%S')
    report_name = "Candidate_Test_Report_" + timestamp + ".html"
    report_path = os.path.join(REPORT_DIR, report_name)
    config.option.htmlpath = report_path


def pytest_html_report_title(report):
    """Set HTML report title"""
    timestamp = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    report.title = "Candidate Management Test Report - " + timestamp


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Add screenshots to HTML report on failure"""
    pytest_html = item.config.pluginmanager.getplugin('html')
    outcome = yield
    report = outcome.get_result()
    setattr(item, "rep_" + report.when, report)
    extra = getattr(report, "extra", [])
    
    if item.rep_setup.passed:
        driver = item.funcargs.get("setup_and_tear_down", None)
        current_url = config['host']
        extra.append(pytest_html.extras.text(f"URL: {current_url}", f"URL: {current_url}"))
        
        if driver:
            browser_name = config["browser_name"]
            extra.append(pytest_html.extras.text(f"Browser: {browser_name}", f"Browser: {browser_name}"))

        if report.failed and item.config.getoption("--html") and driver:
            screenshot_data = driver.get_screenshot_as_base64()
            
            if item.config.getoption("--html"):
                html = ('''<div><a href="data:image/png;base64,{}"><img src="data:image/png;base64,{}" alt="screenshot" \
                       style="width:304px;height:228px;" align="right"/></a></div>''').format(screenshot_data, screenshot_data)
                extra.append(pytest_html.extras.html(html))
            report.extra = extra


@pytest.fixture(scope="function")
def setup_and_tear_down(request):
    """Setup and teardown fixture for each test"""
    test_instance = request.instance
    driver = test_instance.set_up()
    yield driver
    test_instance.tear_down()


@pytest.fixture(scope="session")
def project_root():
    """Get project root directory"""
    global ROOT_DIR
    return ROOT_DIR
