from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time


class FormerEmployeePage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

        # Locators
        self.employees_tab = (By.XPATH, "//a[contains(@href,'employees')]")

        self.former_emp_toggle = (
            By.XPATH, "//button[@aria-label='Show former employees']"
        )

        self.view_overview_btn = (
            By.XPATH,
            "//button[@class='femp-action-btn'][./img[@alt='Edit Employee']]"
        )

        self.status_dropdown_trigger = (
            By.CSS_SELECTOR, "div.status-badge"
        )

        self.active_option = (
            By.XPATH, "//*[text()='Active']"
        )

        self.save_btn = (
            By.XPATH, "//button[normalize-space()='Save Changes']"
        )

    # Generic JS click
    def js_click(self, locator):
        element = self.wait.until(EC.presence_of_element_located(locator))

        self.driver.execute_script(
            "arguments[0].scrollIntoView({block:'center'});", element
        )

        time.sleep(2)

        self.wait.until(EC.element_to_be_clickable(locator))

        self.driver.execute_script(
            "arguments[0].click();", element
        )

    # Navigate to Former Employees
    def navigate_to_former_section(self):

        self.js_click(self.employees_tab)

        time.sleep(2)

        self.js_click(self.former_emp_toggle)

        time.sleep(3)

    # Open Employee Overview
    def open_employee_overview(self):

        self.js_click(self.view_overview_btn)

        time.sleep(3)

    # Change status to Active
    def set_status_to_active(self):

        self.js_click(self.status_dropdown_trigger)

        time.sleep(1)

        self.js_click(self.active_option)

        time.sleep(3)

    # Save changes
    def save_and_confirm(self):

        save_button = self.wait.until(
            EC.presence_of_element_located(self.save_btn)
        )

        self.driver.execute_script(
            "arguments[0].scrollIntoView({block:'center'});", save_button
        )

        time.sleep(2)

        self.wait.until(
            EC.element_to_be_clickable(self.save_btn)
        )

        self.driver.execute_script(
            "arguments[0].click();", save_button
        )

        print("Save Changes button clicked")

        try:
            alert = WebDriverWait(self.driver, 5).until(
                EC.alert_is_present()
            )
            alert.accept()
        except:
            pass