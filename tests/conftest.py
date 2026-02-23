import pytest
from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
from datetime import datetime

@pytest.fixture(scope="function")
def driver():
    options = webdriver.ChromeOptions()

    prefs = {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False
    }
    options.add_experimental_option("prefs", prefs)
    
    options.add_argument("--disable-features=PasswordLeakDetection")
    options.add_argument("--incognito")

    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    # -------------------------------------

    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)
    
    driver.maximize_window()
    yield driver
    driver.quit()

import os

# Hook untuk Screenshot Otomatis (Pass & Fail)
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    # Eksekusi hanya pada saat pemanggilan fungsi test selesai
    if report.when == "call":
        driver = item.funcargs.get('driver')
        if driver:
            # Buat folder evidence jika belum ada
            os.makedirs("reports/evidence", exist_ok=True)
            
            # Tentukan status Passed atau Failed
            status = "FAILED" if report.failed else "PASSED"
            
            # Nama file format: PASSED_test_tc_login_valid.png
            screenshot_name = f"reports/evidence/{status}_{item.name}.png"
            driver.save_screenshot(screenshot_name)