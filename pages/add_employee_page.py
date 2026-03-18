from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
import time
import random


class AddEmployeePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 45)
        # Verify this path is correct for your system
        self.pdf_path = r"C:\Users\Rifna PC\Downloads\EEX5563 Quiz 04.pdf"

    # --- Locators ---
    btn_new_employee = (By.CSS_SELECTOR, "button[aria-label='New Employee']")
    input_name = (By.NAME, "name")
    select_gender = (By.NAME, "gender")
    input_dob = (By.NAME, "dob")
    input_phone = (By.NAME, "phone")
    input_address = (By.NAME, "address")
    input_email = (By.NAME, "email")
    btn_password_refresh = (By.CLASS_NAME, "password-refresh-icon")
    input_user_email = (By.NAME, "userEmail")
    btn_create_step1 = (By.CLASS_NAME, "create-btn")
    select_qualification = (By.NAME, "qualification")
    input_institution = (By.NAME, "institution")
    select_year = (By.NAME, "year")
    section_work_info_header = (By.XPATH, "//*[contains(text(), 'Work Information')]")
    input_join_date = (By.NAME, "joinDate")
    select_designation = (By.NAME, "designation")
    select_role = (By.NAME, "role")
    select_mgmt_role = (By.NAME, "managementRole")
    select_manager = (By.NAME, "reportingManager")
    btn_save = (By.CLASS_NAME, "save-btn")
    nav_employees_sidebar = (By.XPATH, "//span[@class='nav-label' and text()='Employees']")

    # --- Slower Automation Helpers (For Manager Visibility) ---
    def slow_scroll_and_click(self, locator):
        element = self.wait.until(EC.presence_of_element_located(locator))
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
        time.sleep(1.5)
        self.driver.execute_script("arguments[0].click();", element)

    def slow_select(self, locator, value):
        element = self.wait.until(EC.presence_of_element_located(locator))
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
        time.sleep(1)
        Select(element).select_by_value(value)

    def force_react_input(self, locator, value):
        element = self.wait.until(EC.visibility_of_element_located(locator))
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
        time.sleep(0.8)
        self.driver.execute_script("""
            var el = arguments[0];
            var val = arguments[1];
            var setter = Object.getOwnPropertyDescriptor(window.HTMLInputElement.prototype, "value").set;
            setter.call(el, val);
            el.dispatchEvent(new Event('input', { bubbles: true }));
        """, element, value)

    # --- Main Workflow ---
    def fill_registration_workflow(self):
        rand_id = random.randint(1000, 9999)
        emp_name = f"Sherish{rand_id}"

        print(f"Phase 1: Personal Details for {emp_name}")
        self.slow_scroll_and_click(self.btn_new_employee)
        self.force_react_input(self.input_name, emp_name)
        self.slow_select(self.select_gender, "female")
        self.force_react_input(self.input_dob, "2000-12-09")
        self.force_react_input(self.input_phone, f"+94 77{random.randint(1111111, 9999999)}")
        self.force_react_input(self.input_address, "Batticaloa")
        self.force_react_input(self.input_email, f"test{rand_id}@gmail.com")
        self.driver.find_element(*self.btn_password_refresh).click()
        time.sleep(1)
        self.force_react_input(self.input_user_email, emp_name)
        self.slow_scroll_and_click(self.btn_create_step1)

        print("Phase 2: Education")
        time.sleep(2)
        self.slow_select(self.select_qualification, "Bachelor's Degree")
        self.force_react_input(self.input_institution, "Colombo University")
        self.slow_select(self.select_year, "2023")
        self.slow_scroll_and_click((By.XPATH, "//button[text()='Continue']"))

        print("Phase 3: Uploads")
        time.sleep(2)
        file_inputs = self.driver.find_elements(By.XPATH, "//input[@type='file']")
        for inp in file_inputs:
            inp.send_keys(self.pdf_path)
            time.sleep(1)

        # Quick check for Work Information
        self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(2)
        try:
            cont_btn = self.driver.find_element(By.XPATH, "//button[contains(text(), 'Continue')]")
            if cont_btn.is_displayed():
                self.slow_scroll_and_click((By.XPATH, "//button[contains(text(), 'Continue')]"))
        except:
            pass

        print("Phase 4: Work Information")
        header = self.wait.until(EC.presence_of_element_located(self.section_work_info_header))
        self.driver.execute_script("arguments[0].scrollIntoView();", header)
        time.sleep(1.5)

        self.force_react_input(self.input_join_date, "2024-03-07")
        self.slow_select(self.select_designation, "QA Engineer")
        self.slow_select(self.select_role, "employee")
        self.slow_select(self.select_mgmt_role, "Team Lead")
        self.slow_select(self.select_manager, "66")

        print("Action: Clicking Save")
        self.slow_scroll_and_click(self.btn_save)


        print("Wait: Short sync wait (5 seconds)...")
        time.sleep(0.5)

        print("Action: Opening Employee List and Closing.")
        self.slow_scroll_and_click(self.nav_employees_sidebar)

        time.sleep(3)  # Short glance at the list
        print("Process Complete. Test will now close.")