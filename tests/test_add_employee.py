import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from pages.login_page import LoginPage
from pages.add_employee_page import AddEmployeePage


@pytest.fixture
def driver():
    chrome_options = Options()
    # Suppress save password and secure browser popups
    prefs = {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False
    }
    chrome_options.add_experimental_option("prefs", prefs)
    chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
    chrome_options.add_argument("--disable-blink-features=AutomationControlled")
    chrome_options.add_argument("--start-maximized")

    driver = webdriver.Chrome(options=chrome_options)
    yield driver
    driver.quit()


def test_full_employee_registration(driver):
    lp = LoginPage(driver)
    ae = AddEmployeePage(driver)

    driver.get("https://pai-erp-qa.pineappleai.cloud/login")

    # Standard Login
    lp.login("ADMIN001", "Admin@123")
    lp.navigate_to(lp.nav_employees)

    # Start the multistep form filling
    ae.fill_registration_workflow()

    print("Workflow Complete: Data saved and verified in list.")