#This is a special file name. pytest loads it automatically, so every test in that folder can use its fixtures with no imports.
import os
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from screenshot_utility import take_screenshot
from dotenv import load_dotenv
load_dotenv()
@pytest.fixture() #what the test needs
def driver():
    opts = Options()
    #this is for the password manager, incase if it prompts password chage this will handle
    opts.add_experimental_option("prefs",{
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.password_manager_leak_detection": False
    })
    driver=webdriver.Chrome(options=opts)
    driver.maximize_window()

    yield driver #where the test runs
    driver.quit()
@pytest.fixture    
def base_url():
    return os.getenv("BASE_URL")    

@pytest.fixture
def credentials():
    return {
        "username": os.getenv("SAUCE_USERNAME"),
        "password": os.getenv("SAUCE_PASSWORD"),
    }
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item):
    outcome=yield
    report = outcome.get_result()
    if report.when == "call" and report.failed:
        driver = item.funcargs.get("driver")
        if driver:
            take_screenshot(driver,name=f"FAILED_{item.name}")
