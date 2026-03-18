from pages.login_page import LoginPage
from pages.leave_page import LeavePage

def test_leave_approve_then_reject(driver):
    lp = LoginPage(driver)
    leave = LeavePage(driver)

    # 1. Login
    driver.get("https://pai-erp-qa.pineappleai.cloud/login")
    lp.login("ADMIN001", "Admin@123")

    # 2. Go to Leaves
    lp.navigate_to(lp.nav_leaves)

    # 3. Open popup → Approve
    leave.open_leave_popup()
    leave.approve_leave()

    # 4. Open popup again → Reject with mandatory reason
    leave.open_leave_popup()
    # Pass your rejected reason here
    leave.reject_leave("Insufficient staff coverage for these dates.")

    print("Success: Leave approved and then rejected with a reason.")