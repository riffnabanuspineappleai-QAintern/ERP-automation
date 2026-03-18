from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
import time


class LeavePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

        # --- Locators ---
        self.action_btn = (By.XPATH, "//img[@alt='Edit']")
        self.approved_radio = (By.XPATH, "//span[contains(@class,'fd-radio approved')]")
        self.rejected_radio = (By.XPATH, "//span[contains(@class,'fd-radio rejected')]")
        # Updated to ensure we target the textarea/input correctly
        self.rejection_reason_field = (By.ID, "rejected-reason")
        self.update_btn = (By.XPATH, "//button[contains(@class,'fd-update-btn')]")
        self.close_btn = (By.XPATH, "//button[contains(@class,'close')]")

    def js_click(self, locator):
        el = self.wait.until(EC.presence_of_element_located(locator))
        self.driver.execute_script("arguments[0].scrollIntoView({block:'center'});", el)
        time.sleep(2)
        self.driver.execute_script("arguments[0].click();", el)

    def wait_modal_open(self):
        self.wait.until(EC.visibility_of_element_located(self.update_btn))

    def wait_modal_close(self):
        # Increased check to ensure it actually disappears
        self.wait.until(EC.invisibility_of_element_located(self.update_btn))

    def open_leave_popup(self):
        self.js_click(self.action_btn)
        self.wait_modal_open()

    def approve_leave(self):
        self.js_click(self.approved_radio)
        time.sleep(2)
        self.js_click(self.update_btn)
        self.wait_modal_close()

    def reject_leave(self, reason):
        """Selects rejected status and fills in the required reason."""
        # 1. Click the Rejected radio button
        self.js_click(self.rejected_radio)
        time.sleep(2)  # Small wait for the reason field to become active/visible

        # 2. Find and fill the rejection reason field
        reason_input = self.wait.until(EC.element_to_be_clickable(self.rejection_reason_field))
        reason_input.clear()

        # We use send_keys and then send a TAB key to trigger "onBlur" events
        # which often enable the 'Update' button in ERP systems.
        reason_input.send_keys(reason)
        reason_input.send_keys(Keys.TAB)
        time.sleep(2)

        # 3. Click Update using standard click first, then JS if it fails
        try:
            update_el = self.wait.until(EC.element_to_be_clickable(self.update_btn))
            update_el.click()
        except:
            self.js_click(self.update_btn)

        self.wait_modal_close()