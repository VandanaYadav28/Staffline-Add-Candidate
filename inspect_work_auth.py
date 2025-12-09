from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
import time

# Setup Chrome options
chrome_options = Options()
chrome_options.add_argument("--start-maximized")
chrome_options.add_experimental_option("prefs", {
    "credentials_enable_service": False,
    "profile.password_manager_enabled": False
})

driver = webdriver.Chrome(options=chrome_options)
wait = WebDriverWait(driver, 20)

try:
    print("\n" + "="*70)
    print("INSPECTING WORK AUTHORIZATION DROPDOWN")
    print("="*70 + "\n")
    
    # Login
    print("📍 Logging in...")
    driver.get("https://staffline-qa.compunnel.com/Home/Login")
    time.sleep(2)
    
    driver.find_element(By.ID, "txtUserId").send_keys("2184")
    driver.find_element(By.ID, "txtPassword").send_keys("Abcd@1234")
    driver.find_element(By.ID, "signInButton").click()
    
    # Wait for Microsoft SSO if present
    time.sleep(3)
    if "microsoftonline.com" in driver.current_url or "login.live.com" in driver.current_url:
        print("⚠ Microsoft SSO detected, skipping...")
        time.sleep(2)
    
    # Wait for dashboard
    wait.until(EC.url_contains("compunnel.com"))
    print("✅ Logged in successfully\n")
    
    # Navigate to Add Candidate
    print("📍 Navigating to Add Candidate page...")
    driver.get("https://staffline-qa.compunnel.com/AddEditCandidate/Index")
    time.sleep(3)
    
    # Upload resume
    print("📍 Uploading resume...")
    resume_input = wait.until(EC.presence_of_element_located((By.ID, "fuResume")))
    resume_input.send_keys(r"c:\Users\13407\Downloads\7298612.pdf")
    print("✅ Resume uploaded\n")
    
    # Wait for parsing
    print("⏳ Waiting for parsing (20 seconds)...")
    time.sleep(20)
    
    # Find Work Authorization dropdown
    print("\n" + "="*70)
    print("WORK AUTHORIZATION DROPDOWN INSPECTION")
    print("="*70 + "\n")
    
    # Try different possible IDs
    possible_ids = ["ddlWorkAuthQA", "ddlWorkAuth", "ddlWorkAuthorization", "ddlWorkAuthorizationQA", 
                    "ddlUSWorkAuth", "ddlUSWorkAuthQA", "ddlWorkStatus", "ddlWorkStatusQA"]
    
    work_auth_found = False
    
    for dropdown_id in possible_ids:
        try:
            print(f"🔍 Trying ID: {dropdown_id}")
            dropdown = driver.find_element(By.ID, dropdown_id)
            print(f"✅ FOUND: {dropdown_id}")
            
            # Scroll into view
            driver.execute_script("arguments[0].scrollIntoView(true);", dropdown)
            time.sleep(1)
            
            # Get all options
            options = dropdown.find_elements(By.TAG_NAME, "option")
            print(f"\n📋 Total options: {len(options)}\n")
            
            for i, option in enumerate(options):
                value = option.get_attribute("value")
                text = option.text.strip()
                selected = option.is_selected()
                print(f"   Option {i}: value='{value}' | text='{text}' | selected={selected}")
            
            work_auth_found = True
            print(f"\n✅ Use this ID in script: {dropdown_id}\n")
            break
            
        except Exception as e:
            print(f"   ❌ Not found: {dropdown_id}")
            continue
    
    if not work_auth_found:
        print("\n⚠ Work Authorization dropdown not found with common IDs")
        print("🔍 Searching for all SELECT elements containing 'work' or 'auth'...\n")
        
        all_selects = driver.find_elements(By.TAG_NAME, "select")
        for select in all_selects:
            select_id = select.get_attribute("id")
            select_name = select.get_attribute("name")
            
            if select_id and ("work" in select_id.lower() or "auth" in select_id.lower()):
                print(f"\n🎯 Found relevant SELECT: id='{select_id}', name='{select_name}'")
                options = select.find_elements(By.TAG_NAME, "option")
                for option in options[:5]:  # Show first 5 options
                    print(f"   - {option.text}: {option.get_attribute('value')}")
    
    print("\n" + "="*70)
    print("Press Ctrl+C to exit...")
    print("="*70)
    time.sleep(60)
    
except KeyboardInterrupt:
    print("\n\n✅ Inspection completed")
except Exception as e:
    print(f"\n❌ Error: {str(e)}")
finally:
    driver.quit()
