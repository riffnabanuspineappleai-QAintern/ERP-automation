from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC
import time


class ProjectPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 15)

    # ---------- Locators ----------
    btn_new_project = (By.XPATH, "//button[contains(@class, 'prj-primaryBtn')][contains(., 'New Project')]")
    input_project_name = (By.CSS_SELECTOR, "input.prj-input[placeholder='Enter your project name']")
    textarea_description = (By.CSS_SELECTOR, "textarea.prj-textarea")
    select_members = (By.CSS_SELECTOR, "select.prj-input")
    btn_submit_create = (By.CSS_SELECTOR, "button.prj-primaryBtnFull")

    # ---------- Helpers ----------
    def js_click(self, locator, action_name="Element"):
        """Scrolls to element, pauses for visibility, then clicks."""
        print(f"Waiting for {action_name}...")
        element = self.wait.until(EC.element_to_be_clickable(locator))
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
        time.sleep(1.5)  # Pause so manager can see the target button
        self.driver.execute_script("arguments[0].click();", element)
        time.sleep(1)  # Pause for page reaction

    # ---------- Actions ----------
    def create_new_project(self, name, description, member_value):
        """Workflow to create a project with manual waitings."""

        # 1. Click 'New Project' button
        self.js_click(self.btn_new_project, "New Project Button")

        # 2. Enter Project Name
        print(f"Typing Project Name: {name}")
        name_field = self.wait.until(EC.visibility_of_element_located(self.input_project_name))
        time.sleep(1)
        name_field.clear()
        name_field.send_keys(name)
        time.sleep(1)

        # 3. Enter Description
        print("Typing Description...")
        desc_field = self.driver.find_element(*self.textarea_description)
        desc_field.send_keys(description)
        time.sleep(1.5)

        # 4. Select Member
        print(f"Selecting Member ID: {member_value}")
        member_dropdown_el = self.driver.find_element(*self.select_members)
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", member_dropdown_el)
        time.sleep(1)

        member_dropdown = Select(member_dropdown_el)
        member_dropdown.select_by_value(member_value)
        time.sleep(1.5)  # Pause to show the selection

        # 5. Click Create
        self.js_click(self.btn_submit_create, "Submit Create Button")

        # Final wait for UI to process and return to list
        print("Finalizing creation...")
        time.sleep(3)