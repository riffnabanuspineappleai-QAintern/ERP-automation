import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options


@pytest.fixture
def driver():
    """
    Fixture to initialize the Chrome WebDriver for testing.
    Uses Selenium Manager to automatically handle driver versions.
    """
    options = Options()

    # --- Chrome Preferences ---
    # Disables the Google Password Manager and breach popups
    options.add_experimental_option("prefs", {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.default_content_setting_values.notifications": 2
    })

    # --- Automation Resilience ---
    # Removes the 'Chrome is being controlled by automated software' notification
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_argument("--disable-notifications")
    options.add_argument("--disable-infobars")

    # --- Driver Initialization ---
    # Selenium Manager automatically finds/downloads the correct driver for v145
    driver = webdriver.Chrome(options=options)

    # Standard setup for UI automation
    driver.implicitly_wait(10)
    driver.maximize_window()

    yield driver

    # Teardown: Close the browser after the test is finished
    driver.quit()