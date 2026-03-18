import pytest
import time
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.login_page import LoginPage


def test_full_sidebar_navigation(driver):
    # 1. Open Site and Login
    driver.get("https://pai-erp-qa.pineappleai.cloud/login")
    lp = LoginPage(driver)

    lp.login("ADMIN001", "Admin@123")

    # Wait for dashboard with a generous timeout
    WebDriverWait(driver, 20).until(EC.url_contains("dashboard"))
    print("Dashboard loaded.")
    time.sleep(2)  # Settle time

    # 2. Sidebar Navigation Map
    menus = [
        (lp.nav_employees, "employees"),
        (lp.nav_leaves, "leave"),
        (lp.nav_recruitment, "recruitment"),
        (lp.nav_projects, "projects"),
        (lp.nav_payroll, "payroll"),
        (lp.nav_templates, "templates"),
        (lp.nav_settings, "settings")
    ]

    for locator, url_keyword in menus:
        print(f"Navigating to: {url_keyword}")
        lp.navigate_to(locator)

        # Wait until the URL reflects the new page
        WebDriverWait(driver, 15).until(EC.url_contains(url_keyword))

        # Verify success
        assert url_keyword in driver.current_url.lower()
        print(f"Verified: {url_keyword} page is active.")

    # 3. Final Step: Logout
    print("Logging out...")
    lp.navigate_to(lp.nav_logout)

    # Wait for login page to reappear
    WebDriverWait(driver, 15).until(EC.url_contains("login"))
    time.sleep(2)

    assert "login" in driver.current_url
    print("Test Completed: All navigation passed.")