import pytest
import time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from pages.login_page import LoginPage
from pages.edit_employee_page import EditEmployeePage


def test_edit_employee_double_action():
    options = Options()
    options.add_argument("--start-maximized")
    options.add_experimental_option("excludeSwitches", ["enable-automation"])

    driver = webdriver.Chrome(options=options)
    edit = EditEmployeePage(driver)

    try:
        # 1. Login
        driver.get("https://pai-erp-qa.pineappleai.cloud/login")
        LoginPage(driver).login("ADMIN001", "Admin@123")
        time.sleep(3)

        # 2. FIRST EDIT: Inactive Status
        edit.go_to_employees()
        edit.open_edit_page()
        edit.set_inactive_and_save()

        # 3. RE-OPEN: Return to list and open again
        edit.force_return_to_list()
        edit.open_edit_page()

        # 4. SECOND EDIT: Details
        edit.update_details_and_save()

        # 5. FINAL VIEW
        edit.force_return_to_list()
        print("SUCCESS: Employee updated to Inactive and Details changed.")
        time.sleep(5)

    except Exception as e:
        print(f"Test Failed: {e}")
        raise e
    finally:
        driver.quit()