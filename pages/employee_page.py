from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time


class EmployeePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 15)

        # --- Section Tabs ---
        self.btn_current_employee = (By.XPATH, "//span[text()='Current Employee']")
        self.btn_former_employee = (By.XPATH, "//span[text()='Former Employee']")

        # --- Action Icons ---
        self.icon_view = (By.XPATH, "//img[@alt='View Overview']")
        self.icon_edit = (By.XPATH, "//img[@alt='Edit Employee']")

        # --- Back Button ---
        self.btn_back = (By.XPATH, "//img[@alt='Back']")

    def click_js(self, locator, action_name="Element"):
        """Standardized JS click with a pre-click pause for visibility."""
        print(f"Waiting for {action_name}...")
        element = self.wait.until(EC.element_to_be_clickable(locator))

        # Scroll into view so the manager sees the target
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
        time.sleep(3)  # Pause to show what we are about to click

        self.driver.execute_script("arguments[0].click();", element)
        print(f"Clicked {action_name}.")
        time.sleep(3)  # Pause to let the page react

    def perform_view_cycle(self):
        self.click_js(self.icon_view, "View Icon")
        time.sleep(3)  # Wait to see the View Page
        self.click_js(self.btn_back, "Back Button from View")

    def perform_edit_cycle(self):
        self.click_js(self.icon_edit, "Edit Icon")
        time.sleep(3)  # Wait to see the Edit Page
        self.click_js(self.btn_back, "Back Button from Edit")