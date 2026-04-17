import unittest
import pytest
import os
import sys
from selenium import webdriver
from utilities.screen_record import ScreenRecorder
from utilities.email_sender import Email
from utilities.config_reader import read_config
from utilities.progress_popup import ProgressPopup

# Global UI tracking
ui = None
current_test_idx = 0


class BaseTest(unittest.TestCase):
    def setUpDriver(self):
        # Initialize the recorder instance
        self.recorder = ScreenRecorder()
        driver = webdriver.Chrome()
        driver.maximize_window()
        driver.implicitly_wait(10)
        return driver

    def start_recording(self, test_name):
        self.recorder.start(test_name)

    def stop_recording(self, test_name):
        # Determine failure status using the pytest hook attribute
        is_failed = False
        if hasattr(self, "rep_call") and self.rep_call.failed:
            is_failed = True
        self.recorder.stop(test_name, is_failed)


# --- PYTEST HOOKS ---

@pytest.hookimpl(tryfirst=True)
def pytest_collection_finish(session):
    """Triggered after ALL tests are collected. This ensures the total count is correct."""
    global ui
    # session.items now contains the final list of all tests found
    total = len(session.items)
    print(f"\n[DEBUG] Collected {total} tests.")
    ui = ProgressPopup(total)


@pytest.hookimpl(tryfirst=True)
def pytest_runtest_logstart(nodeid):
    """Triggered every time a test starts: Updates Popup."""
    global ui, current_test_idx
    if ui:
        current_test_idx += 1
        # Extract short test name from nodeid
        test_name = nodeid.split("::")[-1]
        ui.update(current_test_idx, test_name)


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Status Detection Hook for Screen Recording."""
    outcome = yield
    rep = outcome.get_result()
    if item.instance:
        setattr(item.instance, "rep_" + rep.when, rep)


@pytest.hookimpl(trylast=True)
def pytest_sessionfinish(session, exitstatus):
    """Triggered when all tests are done: Closes Popup."""
    global ui
    if ui:
        ui.close()


if __name__ == "__main__":

    report_file = "Reports/dashboard.html"

    os.makedirs("Reports", exist_ok=True)


    pytest.main([
        'tests/',
        '-v',
        '-s',
        f'--html-report={report_file}',
        '--title=AUTOMATION TEST DASHBOARD'
    ], plugins=[sys.modules[__name__]])

    # --- Email Logic ---
    # sender = read_config("email", "sender")
    # receiver = read_config("email", "receiver")
    # pwd = read_config("email", "pass_key")
    # Email.send_pytest_report(sender, pwd, receiver, report_file)
