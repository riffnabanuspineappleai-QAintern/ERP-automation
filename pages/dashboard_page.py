from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time


class DashboardPage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    dashboard_menu = (By.XPATH, "//a[@href='/dashboard']")

    # dashboard container (adjust class if needed)
    dashboard_container = (By.XPATH, "//div[contains(@class,'main')]")

    def open_dashboard(self):
        dashboard = self.wait.until(EC.element_to_be_clickable(self.dashboard_menu))
        self.driver.execute_script("arguments[0].click();", dashboard)
        time.sleep(2)

    def scroll_dashboard(self):

        container = self.wait.until(
            EC.presence_of_element_located(self.dashboard_container)
        )

        # Scroll down
        self.driver.execute_script(
            "arguments[0].scrollTop = arguments[0].scrollHeight", container
        )
        print("Scrolled down")

        time.sleep(3)

        # Scroll up
        self.driver.execute_script(
            "arguments[0].scrollTop = 0", container
        )
        print("Scrolled up")

        time.sleep(2)