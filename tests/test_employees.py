import pytest
import time
from pages.login_page import LoginPage
from pages.employee_page import EmployeePage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_employee_module_functions(driver):
    # 1. Initialize both Page Objects
    lp = LoginPage(driver)
    ep = EmployeePage(driver)

    # 2. Open Site and Login
    print("Opening Login Page...")
    driver.get("https://pai-erp-qa.pineappleai.cloud/login")
    lp.login("ADMIN001", "Admin@123")

    # Wait for Dashboard to settle
    WebDriverWait(driver, 15).until(EC.url_contains("dashboard"))
    time.sleep(2)

    # 3. Navigate to Employee Page
    print("Navigating to Employee Module...")
    lp.navigate_to(lp.nav_employees)
    WebDriverWait(driver, 15).until(EC.url_contains("employees"))
    time.sleep(2)  # Stabilization wait

    # 4. Start Employee Specific Tests
    # Step A: Click Current Employee
    ep.click_js(ep.btn_current_employee, "Current Employee Tab")
    time.sleep(1.5)

    # Step B: Test View Icon and Return
    print("Starting View Cycle...")
    ep.perform_view_cycle()
    time.sleep(2)

    # Step C: Test Edit Icon and Return
    print("Starting Edit Cycle...")
    ep.perform_edit_cycle()
    time.sleep(2)

    # Step D: Test Former Employee button
    print("Checking Former Employee Tab...")
    ep.click_js(ep.btn_former_employee, "Former Employee Tab")
    time.sleep(3)  # Stay on former employee tab for a moment

    # 5. Final validation
    print("Employee Module test passed: Current, View, Edit, and Former tabs verified.")
    assert "employees" in driver.current_url