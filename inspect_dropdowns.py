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
    print("INSPECTING SUB DOMAIN AND PRIMARY SKILLS DROPDOWNS")
    print("="*70 + "\n")
    
    # Login
    print("📍 Logging in...")
    driver.get("https://staffline-qa.compunnel.com/Home/Login")
    time.sleep(3)
    
    userid = wait.until(EC.presence_of_element_located((By.ID, "txtUserId")))
    userid.send_keys("2184")
    driver.find_element(By.ID, "txtPassword").send_keys("Abcd@1234")
    driver.find_element(By.ID, "signInButton").click()
    time.sleep(8)
    
    # Navigate to Add Candidate
    print("📍 Navigating to Add Candidate...")
    driver.get("https://staffline-qa.compunnel.com/AddEditCandidate/Index")
    time.sleep(3)
    
    # Upload resume
    print("📍 Uploading resume...")
    resume_input = wait.until(EC.presence_of_element_located((By.ID, "fuResume")))
    resume_input.send_keys(r"c:\Users\13407\Downloads\7298612.pdf")
    time.sleep(20)
    
    print("📍 Selecting Domain: IT...")
    domain = driver.find_element(By.ID, "ddlProjectTypeQ")
    driver.execute_script("arguments[0].scrollIntoView(true);", domain)
    time.sleep(1)
    it_option = driver.find_element(By.XPATH, "//select[@id='ddlProjectTypeQ']/option[contains(text(),'IT')]")
    driver.execute_script("arguments[0].selected = true; arguments[0].dispatchEvent(new Event('change'));", it_option)
    print("✅ Domain: IT selected\n")
    
    # Check Sub Domain dropdown every second for 10 seconds
    print("="*70)
    print("SUB DOMAIN DROPDOWN - Checking for 10 seconds")
    print("="*70)
    for i in range(10):
        time.sleep(1)
        subdomain = driver.find_element(By.ID, "ddlSubDomainQ")
        options = subdomain.find_elements(By.TAG_NAME, "option")
        print(f"\nAfter {i+1} second(s): {len(options)} options")
        for opt in options:
            value = opt.get_attribute("value")
            text = opt.text.strip()
            print(f"   - value='{value}' | text='{text}'")
    
    # Check Primary Skills dropdown
    print("\n" + "="*70)
    print("PRIMARY SKILLS DROPDOWN - Checking for 10 seconds")
    print("="*70)
    for i in range(10):
        time.sleep(1)
        primary_skill = driver.find_element(By.ID, "ddlPrimarySkill_0")
        options = primary_skill.find_elements(By.TAG_NAME, "option")
        print(f"\nAfter {i+1} second(s): {len(options)} options")
        for opt in options[:10]:  # Show first 10
            value = opt.get_attribute("value")
            text = opt.text.strip()
            print(f"   - value='{value}' | text='{text}'")
        if len(options) > 10:
            print(f"   ... and {len(options) - 10} more options")
    
    print("\n" + "="*70)
    print("Press Ctrl+C to exit...")
    print("="*70)
    time.sleep(120)
    
except KeyboardInterrupt:
    print("\n\n✅ Inspection completed")
except Exception as e:
    print(f"\n❌ Error: {str(e)}")
    import traceback
    traceback.print_exc()
finally:
    driver.quit()
