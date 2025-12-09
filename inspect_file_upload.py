"""
Script to inspect file upload elements on Add Candidate page
"""
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import time

LOGIN_URL = "https://staffline-qa.compunnel.com/Login/Login"
USERNAME = "2184"
PASSWORD = "Abcd@1234"

service = Service(ChromeDriverManager().install())
chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("prefs", {
    "credentials_enable_service": False,
    "profile.password_manager_enabled": False,
})

driver = webdriver.Chrome(service=service, options=chrome_options)
driver.maximize_window()
wait = WebDriverWait(driver, 20)

try:
    # Login
    print("Logging in...")
    driver.get(LOGIN_URL)
    time.sleep(3)
    
    username_field = wait.until(EC.element_to_be_clickable((By.ID, "txtUserId")))
    password_field = wait.until(EC.element_to_be_clickable((By.ID, "txtPassword")))
    
    username_field.send_keys(USERNAME)
    password_field.send_keys(PASSWORD)
    
    login_button = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[@type='submit' and text()='Log In']")))
    login_button.click()
    
    time.sleep(5)
    print("✅ Login completed\n")
    
    # Navigate to Add Candidate page
    print("Navigating to Add Candidate page...")
    driver.get("https://staffline-qa.compunnel.com/AddEditCandidate/Index")
    time.sleep(5)
    
    print("="*70)
    print("INSPECTING FILE UPLOAD ELEMENTS")
    print("="*70)
    
    # Find all input elements
    all_inputs = driver.find_elements(By.TAG_NAME, "input")
    print(f"\nTotal <input> elements: {len(all_inputs)}\n")
    
    file_inputs = []
    for idx, inp in enumerate(all_inputs, 1):
        input_type = inp.get_attribute("type")
        input_id = inp.get_attribute("id")
        input_name = inp.get_attribute("name")
        input_class = inp.get_attribute("class")
        is_visible = inp.is_displayed()
        
        if input_type == "file":
            file_inputs.append({
                'index': idx,
                'id': input_id,
                'name': input_name,
                'class': input_class,
                'visible': is_visible
            })
    
    print(f"File input elements found: {len(file_inputs)}\n")
    
    if file_inputs:
        print("File Input Details:")
        print("-"*70)
        for fi in file_inputs:
            print(f"Index: {fi['index']}")
            print(f"  ID: {fi['id']}")
            print(f"  Name: {fi['name']}")
            print(f"  Class: {fi['class']}")
            print(f"  Visible: {fi['visible']}")
            print()
    else:
        print("⚠ No file input elements found!")
        print("\nLooking for alternative upload mechanisms...")
        
        # Look for upload buttons or links
        buttons_with_upload = driver.find_elements(By.XPATH, "//*[contains(translate(text(),'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),'upload') or contains(translate(text(),'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),'resume')]")
        print(f"\nElements with 'upload' or 'resume' text: {len(buttons_with_upload)}")
        
        for idx, elem in enumerate(buttons_with_upload[:10], 1):
            print(f"{idx}. Tag: {elem.tag_name}, Text: '{elem.text[:50]}'")
    
    # Look for iframes
    iframes = driver.find_elements(By.TAG_NAME, "iframe")
    print(f"\n<iframe> elements found: {len(iframes)}")
    if iframes:
        print("⚠ Page contains iframes - file input might be inside one")
    
    print("\n" + "="*70)
    print(f"Current URL: {driver.current_url}")
    print(f"Page Title: {driver.title}")
    print("="*70)
    
    # Save screenshot
    driver.save_screenshot("add_candidate_page.png")
    print("\n📸 Screenshot saved: add_candidate_page.png")
    
    print("\n⏱ Browser will stay open for 60 seconds for manual inspection...")
    time.sleep(60)
    
except Exception as e:
    print(f"Error: {str(e)}")
    driver.save_screenshot("inspection_error.png")
    print("\n⏱ Browser will stay open for 60 seconds...")
    time.sleep(60)
finally:
    driver.quit()
    print("\n✅ Browser closed")
