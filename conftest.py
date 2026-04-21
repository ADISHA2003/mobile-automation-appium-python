import os
import pytest
from appium import webdriver
from appium.options.android import UiAutomator2Options

@pytest.fixture(scope="function")
def driver():

    options = UiAutomator2Options()
    options.platform_name = "Android"
    options.device_name = "Android"
    options.udid = os.getenv("ANDROID_UDID", "8TCAZLO7758L6DDQ")
    options.app_package = "com.android.settings"
    options.app_activity = ".Settings"
    options.no_reset = True

    driver = webdriver.Remote("http://127.0.0.1:4723", options=options)

    yield driver

    driver.quit()