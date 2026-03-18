from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

class LoginPage:
    def __init__(self, driver):
        self.driver = driver
        # Increased base wait time for slower environments
        self.wait = WebDriverWait(self.driver, 20)

        # --- Login Locators ---
        self.username_field = (By.XPATH, "//input[@aria-label='Employee ID']")
        self.password_field = (By.XPATH, "//input[@aria-label='Password']")
        self.login_button = (By.XPATH, "//button[contains(@class, 'welcome-login-btn')]")

        # --- Sidebar Navigation Locators ---
        self.nav_employees = (By.XPATH, "//a[@href='/employees']")
        self.nav_leaves = (By.XPATH, "//a[@href='/leave']")
        self.nav_recruitment = (By.XPATH, "//a[@href='/recruitment']")
        self.nav_projects = (By.XPATH, "//a[@href='/projects']")
        self.nav_payroll = (By.XPATH, "//a[@href='/payroll']")
        self.nav_templates = (By.XPATH, "//a[@href='/templates']")
        self.nav_settings = (By.XPATH, "//a[@href='/settings']")
        self.nav_logout = (By.XPATH, "//a[@href='/logout']")

    def login(self, user, pwd):
        """Logs into the system with visibility waits."""
        self.wait.until(EC.visibility_of_element_located(self.username_field)).send_keys(user)
        time.sleep(1) # Slow pace for visibility
        self.driver.find_element(*self.password_field).send_keys(pwd)
        time.sleep(1)
        btn = self.wait.until(EC.element_to_be_clickable(self.login_button))
        self.driver.execute_script("arguments[0].click();", btn)

    def navigate_to(self, menu_locator):
        """Navigates with an explicit wait and a 2-second pause for the manager to see the change."""
        element = self.wait.until(EC.element_to_be_clickable(menu_locator))
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
        time.sleep(1) # Wait before click
        self.driver.execute_script("arguments[0].click();", element)
        time.sleep(2) # Wait after click so the page is visible to the human eye