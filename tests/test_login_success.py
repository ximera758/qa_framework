from pages.login_page import LoginPage
from pages.secure_area_page import SecureAreaPage

def test_valid_login(browser):
    login_page = LoginPage(browser)
    login_page.open()
    login_page.enter_username("student")
    login_page.enter_password("Password123")
    login_page.click_login()

    secure_page = SecureAreaPage(browser)
    assert "Logged In Successfully" in secure_page.get_message()
    assert secure_page.is_logout_button_visible()