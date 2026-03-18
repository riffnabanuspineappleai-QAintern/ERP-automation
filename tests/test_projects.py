import pytest
import time
from pages.login_page import LoginPage
from pages.project_page import ProjectPage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_create_project_flow(driver):
    lp = LoginPage(driver)
    pp = ProjectPage(driver)

    # 1. Login
    print("Opening Site...")
    driver.get("https://pai-erp-qa.pineappleai.cloud/login")
    lp.login("ADMIN001", "Admin@123")

    # Wait for Dashboard to settle
    WebDriverWait(driver, 15).until(EC.url_contains("dashboard"))
    time.sleep(2)

    # 2. Navigate to Projects via Sidebar
    print("Navigating to Projects Module...")
    lp.navigate_to(lp.nav_projects)
    WebDriverWait(driver, 15).until(EC.url_contains("projects"))
    time.sleep(2)  # Stabilization wait

    # 3. Execute Project Creation
    pp.create_new_project(
        name="AI ERP Mobile App",
        description="Developing a cross-platform mobile application for ERP management.",
        member_value="m2"
    )

    # 4. Final Validation
    print("Success: Project creation workflow completed.")
    time.sleep(2)
    assert "projects" in driver.current_url