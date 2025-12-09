from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.select import Select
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
    print("INSPECTING PRIMARY SKILLS DROPDOWN")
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
    
    # Find Primary Skills dropdown
    print("\n" + "="*70)
    print("PRIMARY SKILLS DROPDOWN INSPECTION")
    print("="*70 + "\n")
    
    primary_skill = driver.find_element(By.ID, "ddlPrimarySkill_0")
    driver.execute_script("arguments[0].scrollIntoView(true);", primary_skill)
    time.sleep(1)
    
    select = Select(primary_skill)
    options = select.options
    
    print(f"📋 Total options: {len(options)}\n")
    
    for i, option in enumerate(options[:20]):  # Show first 20
        value = option.get_attribute("value")
        text = option.text.strip()
        selected = option.is_selected()
        print(f"   Option {i}: value='{value}' | text='{text}' | selected={selected}")
    
    if len(options) > 20:
        print(f"\n   ... and {len(options) - 20} more options")
    
    print("\n" + "="*70)
    print("Press Ctrl+C to exit...")
    print("="*70)
    time.sleep(60)
    
except KeyboardInterrupt:
    print("\n\n✅ Inspection completed")
except Exception as e:
    print(f"\n❌ Error: {str(e)}")
    import traceback
    traceback.print_exc()
finally:
    driver.quit()
