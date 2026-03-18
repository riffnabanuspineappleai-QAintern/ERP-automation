from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
import time


class EditEmployeePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 25)

        # ---------- Locators ----------
        self.employees_tab = (By.XPATH, "//a[contains(@href,'employees')]")
        # Specific locator for the Edit button (using the image alt provided)
        self.edit_btn = (By.XPATH, "(//button[.//img[@alt='Edit Employee']])[1]")

        self.status_dropdown_trigger = (By.CSS_SELECTOR, "div.status-badge")
        self.inactive_option = (By.XPATH, "//*[text()='Inactive']")

        self.select_designation = (By.NAME, "designation")
        self.select_department = (By.NAME, "department")
        self.select_mgmt_role = (By.NAME, "management_role")

        self.save_btn = (By.CSS_SELECTOR, "button.save-btn")

    def js_click(self, locator):
        """Scrolls to element and clicks using JS to avoid interception."""
        element = self.wait.until(EC.presence_of_element_located(locator))
        self.driver.execute_script("arguments[0].scrollIntoView({block:'center'});", element)
        time.sleep(3)  # Manager needs to see the focus
        self.driver.execute_script("arguments[0].click();", element)
        time.sleep(3)

    def slow_select(self, locator, value):
        """Selects from dropdown with visible pauses."""
        element = self.wait.until(EC.visibility_of_element_located(locator))
        self.driver.execute_script("arguments[0].scrollIntoView({block:'center'});", element)
        time.sleep(3)
        Select(element).select_by_value(value)
        print(f"Selected: {value}")
        time.sleep(3)

    def go_to_employees(self):
        print("Navigating to Employee List...")
        self.js_click(self.employees_tab)
        self.wait.until(EC.presence_of_element_located(self.edit_btn))
        time.sleep(3)

    def open_edit_page(self):
        print("Opening Edit Employee Page...")
        self.js_click(self.edit_btn)
        # Wait specifically for the edit form to load
        self.wait.until(EC.visibility_of_element_located(self.status_dropdown_trigger))
        time.sleep(3)

    def set_inactive_and_save(self):
        print("Step: Changing Status to Inactive")
        self.js_click(self.status_dropdown_trigger)
        time.sleep(3)
        self.js_click(self.inactive_option)
        self.save_and_confirm()

    def update_details_and_save(self):
        print("Step: Updating Designation, Department, and Role")
        self.slow_select(self.select_designation, "QA Engineer")
        self.slow_select(self.select_department, "1")  # IT
        self.slow_select(self.select_mgmt_role, "Team Leader")
        self.save_and_confirm()

    def save_and_confirm(self):
        print("Clicking Save Changes...")
        self.js_click(self.save_btn)
        try:
            # Wait for browser alert
            alert = self.wait.until(EC.alert_is_present())
            time.sleep(3)
            alert.accept()
            print("Alert Accepted.")
            time.sleep(3)
        except TimeoutException:
            print("No alert appeared, proceeding...")

    def force_return_to_list(self):
        """Ensures we are back on the list page for the next action."""
        print("Refreshing/Returning to Employee List...")
        self.driver.get("https://pai-erp-qa.pineappleai.cloud/employees")
        self.wait.until(EC.presence_of_element_located(self.edit_btn))
        time.sleep(3)