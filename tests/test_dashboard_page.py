import pytest
import time
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage


def test_dashboard_sidebar(driver):

    driver.get("https://pai-erp-qa.pineappleai.cloud/login")

    lp = LoginPage(driver)
    dp = DashboardPage(driver)

    # Login
    lp.login("ADMIN001", "Admin@123")

    # Wait for dashboard
    WebDriverWait(driver, 20).until(EC.url_contains("dashboard"))
    print("Login successful")

    time.sleep(2)

    # Click dashboard sidebar
    dp.open_dashboard()

    # Scroll dashboard
    dp.scroll_dashboard()

    print("Dashboard automation completed")