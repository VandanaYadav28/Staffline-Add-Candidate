"""
Script to inspect form fields after resume upload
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
RESUME_PATH = r"c:\Users\13407\Downloads\7298609.pdf"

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
    
    # Navigate to Add Candidate
    driver.get("https://staffline-qa.compunnel.com/AddEditCandidate/Index")
    time.sleep(3)
    print("✅ Navigated to Add Candidate page\n")
    
    # Upload resume
    file_input = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "input[type='file']")))
    file_input.send_keys(RESUME_PATH)
    print("✅ Resume uploaded\n")
    
    # Wait for parsing
    print("⏳ Waiting 10 seconds for resume parsing...")
    time.sleep(10)
    
    print("\n" + "="*70)
    print("INSPECTING FORM FIELDS")
    print("="*70)
    
    # Find all input fields
    all_inputs = driver.find_elements(By.TAG_NAME, "input")
    print(f"\n📝 INPUT FIELDS ({len(all_inputs)}):")
    print("-"*70)
    
    for idx, inp in enumerate(all_inputs[:30], 1):  # Show first 30
        input_type = inp.get_attribute("type")
        input_id = inp.get_attribute("id")
        input_name = inp.get_attribute("name")
        input_value = inp.get_attribute("value")
        input_placeholder = inp.get_attribute("placeholder")
        
        if input_type not in ["hidden", "file", "checkbox"]:
            print(f"\n{idx}. Type: {input_type}")
            print(f"   ID: {input_id}")
            print(f"   Name: {input_name}")
            print(f"   Placeholder: {input_placeholder}")
            print(f"   Value: {input_value[:50] if input_value else ''}")
    
    # Find all select/dropdown fields
    all_selects = driver.find_elements(By.TAG_NAME, "select")
    print(f"\n\n📋 SELECT/DROPDOWN FIELDS ({len(all_selects)}):")
    print("-"*70)
    
    for idx, sel in enumerate(all_selects, 1):
        select_id = sel.get_attribute("id")
        select_name = sel.get_attribute("name")
        selected_option = sel.get_attribute("value")
        
        print(f"\n{idx}. ID: {select_id}")
        print(f"   Name: {select_name}")
        print(f"   Selected Value: {selected_option}")
    
    # Find all buttons
    all_buttons = driver.find_elements(By.TAG_NAME, "button")
    print(f"\n\n🔘 BUTTONS ({len(all_buttons)}):")
    print("-"*70)
    
    for idx, btn in enumerate(all_buttons, 1):
        btn_id = btn.get_attribute("id")
        btn_text = btn.text
        btn_type = btn.get_attribute("type")
        btn_class = btn.get_attribute("class")
        
        if btn_text or btn_id:
            print(f"\n{idx}. Text: '{btn_text}'")
            print(f"   ID: {btn_id}")
            print(f"   Type: {btn_type}")
            print(f"   Class: {btn_class}")
    
    # Also check for input type="button" or "submit"
    submit_inputs = driver.find_elements(By.CSS_SELECTOR, "input[type='submit'], input[type='button']")
    if submit_inputs:
        print(f"\n\n📤 SUBMIT/BUTTON INPUTS ({len(submit_inputs)}):")
        print("-"*70)
        for idx, inp in enumerate(submit_inputs, 1):
            print(f"\n{idx}. ID: {inp.get_attribute('id')}")
            print(f"   Value: {inp.get_attribute('value')}")
            print(f"   Name: {inp.get_attribute('name')}")
    
    print("\n" + "="*70)
    print("Current URL:", driver.current_url)
    print("="*70)
    
    print("\n⏱ Browser will stay open for 60 seconds for manual inspection...")
    time.sleep(60)
    
except Exception as e:
    print(f"Error: {str(e)}")
    import traceback
    traceback.print_exc()
    print("\n⏱ Browser will stay open for 60 seconds...")
    time.sleep(60)
finally:
    driver.quit()
    print("\n✅ Browser closed")
