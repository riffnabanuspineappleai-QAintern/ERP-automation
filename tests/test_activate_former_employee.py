import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from pages.login_page import LoginPage
from pages.former_employee_page import FormerEmployeePage


def test_activate_former_employee_workflow():

    options = Options()

    prefs = {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False
    }

    options.add_experimental_option("prefs", prefs)
    options.add_argument("--disable-save-password-bubble")
    options.add_argument("--start-maximized")
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    options.add_argument("--disable-blink-features=AutomationControlled")

    driver = webdriver.Chrome(options=options)

    try:
        driver.get("https://pai-erp-qa.pineappleai.cloud/login")

        login = LoginPage(driver)
        login.login("ADMIN001", "Admin@123")

        former_page = FormerEmployeePage(driver)

        # Navigate to Former Employees
        former_page.navigate_to_former_section()

        # Open employee overview
        former_page.open_employee_overview()

        # Change status
        former_page.set_status_to_active()

        # Save changes
        former_page.save_and_confirm()

        print("Success: Former employee activated.")

    finally:
        driver.quit()