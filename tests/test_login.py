from pages.login_page import LoginPage

def test_invalid_login(browser):
    login_page = LoginPage(browser)
    login_page.open()
    login_page.enter_username("wrong_user")
    login_page.enter_password("wrong_pass")
    login_page.click_login()

    assert "Your username is invalid!" in login_page.get_error_message()