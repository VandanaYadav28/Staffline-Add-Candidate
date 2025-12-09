from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service as ChromeService
from tests.base_test import BaseTest
from utils.config_loader import config
from utils.wait import Wait


class BaseUITest(BaseTest):
    driver = None
    wait = None

    def set_up(self):
        """Setup browser and driver"""
        browser_name = config["browser_name"]
        run_headless = True if (config["run_headless"].lower() == "y") else False
        
        if browser_name.lower() == "chrome":
            chrome_options = webdriver.ChromeOptions()
            chrome_options.add_argument("--window-size=1920x1080")
            
            # Disable password manager
            chrome_options.add_experimental_option("prefs", {
                "credentials_enable_service": False,
                "profile.password_manager_enabled": False,
                "profile.default_content_setting_values.notifications": 2,
                "profile.password_manager_leak_detection": False,
                "autofill.profile_enabled": False
            })
            chrome_options.add_argument("--disable-blink-features=AutomationControlled")
            chrome_options.add_argument("--disable-save-password-bubble")
            chrome_options.add_argument("--disable-features=PasswordManager")
            chrome_options.add_experimental_option("excludeSwitches", ["enable-automation", "enable-logging"])
            
            if run_headless:
                chrome_options.add_argument("--headless")
            chrome_options.add_argument("--disable-gpu")

            service = ChromeService(ChromeDriverManager().install())
            self.driver = webdriver.Chrome(service=service, options=chrome_options)
        else:
            raise ValueError(f"Browser {browser_name} is not supported")
        
        self.driver.maximize_window()
        self.wait = Wait(self.driver, timeout=config.get("wait_timeout", 60))
        return self.driver

    def tear_down(self):
        """Cleanup after test"""
        if self.driver:
            self.driver.quit()

    def log_in_as_saved_user(self):
        """Login with credentials from config"""
        url = config['host']
        username = config['credentials']['username']
        password = config['credentials']['password']

        self.driver.get(url)
        from pages.login_page.login_page import LoginPage
        login_page = LoginPage(self.driver)
        login_page.login(username, password)
        
        # Handle Microsoft SSO if redirected
        login_page.handle_microsoft_sso_login(username, password)
        
        return login_page

    def navigate_to_add_candidate(self):
        """Navigate to Add Candidate page"""
        # Wait for page to load after login
        self.wait.until(lambda d: "AddEditCandidate" in d.current_url or "Dashboard" in d.current_url)
        
        # Navigate to Add Candidate page
        add_candidate_url = config['host'].replace('/Account/Login', '/AddEditCandidate/Index')
        self.driver.get(add_candidate_url)
        
        from pages.add_candidate_page.add_candidate_page import AddCandidatePage
        return AddCandidatePage(self.driver)
