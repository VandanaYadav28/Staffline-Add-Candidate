import time
from pages.base.base_page import BasePage
from pages.login_page.login_page_props import LoginPageProps


class LoginPage(BasePage, LoginPageProps):
    def __init__(self, driver):
        super().__init__(driver)
        self.wait.wait_for_element(self.username_field_loc)

    def login(self, username, password):
        """Login with credentials"""
        self.username_field.clear()
        self.username_field.send_keys(username)
        self.password_field.clear()
        self.password_field.send_keys(password)
        time.sleep(1)
        self.login_button.click()
        time.sleep(3)
        
    def handle_microsoft_sso_login(self, username, password):
        """Handle Microsoft SSO if redirected"""
        if "microsoftonline.com" in self._driver.current_url:
            print("🔄 Detected Microsoft SSO page - handling authentication...")
            
            # Enter Microsoft email
            from selenium.webdriver.common.by import By
            ms_email_field = self.wait.wait_for_element_to_be_clickable((By.NAME, "loginfmt"))
            ms_email_field.clear()
            ms_email_field.send_keys(username)
            
            # Click Next
            ms_next_btn = self.wait.wait_for_element_to_be_clickable((By.ID, "idSIButton9"))
            ms_next_btn.click()
            time.sleep(2)
            
            # Enter Microsoft password
            ms_password_field = self.wait.wait_for_element_to_be_clickable((By.NAME, "passwd"))
            ms_password_field.clear()
            ms_password_field.send_keys(password)
            
            # Click Sign in
            ms_signin_btn = self.wait.wait_for_element_to_be_clickable((By.ID, "idSIButton9"))
            ms_signin_btn.click()
            time.sleep(3)
            
            # Handle "Stay signed in?" if appears
            try:
                stay_signed_in_btn = self.wait.wait_for_element_to_be_clickable((By.ID, "idSIButton9"), timeout=5)
                stay_signed_in_btn.click()
            except:
                pass
            
            time.sleep(5)
