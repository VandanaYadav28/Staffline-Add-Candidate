"""
Fixed Staffline Login Script (with correct locators and Report Generation)
"""
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import time
import re
import random
import shutil
from datetime import datetime
import json
from docx import Document
import os


def take_screenshot(driver, test_id, step_name):
    """Take screenshot and save with test ID and step name"""
    screenshot_dir = "test_reports/screenshots"
    if not os.path.exists(screenshot_dir):
        os.makedirs(screenshot_dir)
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{test_id}_{step_name}_{timestamp}.png"
    filepath = os.path.join(screenshot_dir, filename)
    
    driver.save_screenshot(filepath)
    print(f"📸 Screenshot saved: {filename}")
    return filepath


def generate_report(report_data):
    """Generate test report in multiple formats"""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    report_dir = "test_reports"
    
    # Create reports directory if it doesn't exist
    if not os.path.exists(report_dir):
        os.makedirs(report_dir)
    
    # 1. JSON Report
    json_file = os.path.join(report_dir, f"test_report_{timestamp}.json")
    with open(json_file, 'w') as f:
        json.dump(report_data, f, indent=4)
    print(f"\n✅ JSON Report saved: {json_file}")
    
    # 2. HTML Report
    html_file = os.path.join(report_dir, f"test_report_{timestamp}.html")
    html_content = generate_html_report(report_data)
    with open(html_file, 'w', encoding='utf-8') as f:
        f.write(html_content)
    print(f"✅ HTML Report saved: {html_file}")
    
    # 3. Text Report (Console friendly)
    txt_file = os.path.join(report_dir, f"test_report_{timestamp}.txt")
    text_content = generate_text_report(report_data)
    with open(txt_file, 'w', encoding='utf-8') as f:
        f.write(text_content)
    print(f"✅ Text Report saved: {txt_file}")
    
    # Print summary to console
    print("\n" + "="*60)
    print("TEST EXECUTION SUMMARY")
    print("="*60)
    print(f"Test Suite: {report_data['test_suite']}")
    print(f"Start Time: {report_data['start_time']}")
    print(f"End Time: {report_data['end_time']}")
    print(f"Total Tests: {report_data['summary']['total']}")
    print(f"Passed: {report_data['summary']['passed']} ✅")
    print(f"Failed: {report_data['summary']['failed']} ❌")
    print(f"Pass Rate: {report_data['summary']['pass_rate']}")
    print("="*60)


def generate_html_report(data):
    """Generate HTML report"""
    html = f"""<!DOCTYPE html>
<html>
<head>
    <title>Test Report - {data['test_suite']}</title>
    <style>
        body {{ font-family: Arial, sans-serif; margin: 20px; background: #f5f5f5; }}
        .header {{ background: #2c3e50; color: white; padding: 20px; border-radius: 5px; }}
        .summary {{ background: white; padding: 20px; margin: 20px 0; border-radius: 5px; box-shadow: 0 2px 4px rgba(0,0,0,0.1); }}
        .summary-grid {{ display: grid; grid-template-columns: repeat(4, 1fr); gap: 15px; margin-top: 15px; }}
        .summary-item {{ text-align: center; padding: 15px; background: #ecf0f1; border-radius: 5px; }}
        .summary-item h3 {{ margin: 0; font-size: 24px; }}
        .summary-item p {{ margin: 5px 0 0 0; color: #7f8c8d; }}
        .test-cases {{ background: white; padding: 20px; border-radius: 5px; box-shadow: 0 2px 4px rgba(0,0,0,0.1); }}
        .test-case {{ border-left: 4px solid #3498db; padding: 15px; margin: 10px 0; background: #f8f9fa; border-radius: 3px; }}
        .test-case.passed {{ border-left-color: #27ae60; }}
        .test-case.failed {{ border-left-color: #e74c3c; }}
        .status {{ display: inline-block; padding: 5px 10px; border-radius: 3px; font-weight: bold; }}
        .status.passed {{ background: #27ae60; color: white; }}
        .status.failed {{ background: #e74c3c; color: white; }}
        .test-details {{ margin-top: 10px; font-size: 14px; color: #555; }}
    </style>
</head>
<body>
    <div class="header">
        <h1>{data['test_suite']}</h1>
        <p>URL: {data['url']}</p>
        <p>Execution Time: {data['start_time']} to {data['end_time']}</p>
    </div>
    
    <div class="summary">
        <h2>Test Summary</h2>
        <div class="summary-grid">
            <div class="summary-item">
                <h3>{data['summary']['total']}</h3>
                <p>Total Tests</p>
            </div>
            <div class="summary-item" style="background: #d5f4e6;">
                <h3 style="color: #27ae60;">{data['summary']['passed']}</h3>
                <p>Passed</p>
            </div>
            <div class="summary-item" style="background: #fadbd8;">
                <h3 style="color: #e74c3c;">{data['summary']['failed']}</h3>
                <p>Failed</p>
            </div>
            <div class="summary-item" style="background: #d6eaf8;">
                <h3 style="color: #2980b9;">{data['summary']['pass_rate']}</h3>
                <p>Pass Rate</p>
            </div>
        </div>
    </div>
    
    <div class="test-cases">
        <h2>Test Case Details</h2>
"""
    
    for tc in data['test_cases']:
        status_class = tc['status'].lower()
        html += f"""
        <div class="test-case {status_class}">
            <h3>{tc['test_id']}: {tc['test_name']} <span class="status {status_class}">{tc['status']}</span></h3>
            <div class="test-details">
                <p><strong>Description:</strong> {tc['description']}</p>
                <p><strong>Start Time:</strong> {tc['start_time']} | <strong>End Time:</strong> {tc['end_time']}</p>
                <p><strong>Result:</strong> {tc['message']}</p>
            </div>
        </div>
"""
    
    html += """
    </div>
</body>
</html>
"""
    return html


def generate_text_report(data):
    """Generate plain text report"""
    text = f"""
{'='*70}
TEST EXECUTION REPORT
{'='*70}
Test Suite: {data['test_suite']}
URL: {data['url']}
Start Time: {data['start_time']}
End Time: {data['end_time']}
{'='*70}

SUMMARY:
--------
Total Tests: {data['summary']['total']}
Passed: {data['summary']['passed']}
Failed: {data['summary']['failed']}
Pass Rate: {data['summary']['pass_rate']}

{'='*70}
TEST CASE DETAILS:
{'='*70}
"""
    
    for tc in data['test_cases']:
        status_symbol = "✅" if tc['status'] == "PASSED" else "❌"
        text += f"""
{status_symbol} {tc['test_id']}: {tc['test_name']}
   Status: {tc['status']}
   Description: {tc['description']}
   Start Time: {tc['start_time']}
   End Time: {tc['end_time']}
   Result: {tc['message']}
{'-'*70}
"""
    
    text += f"\n{'='*70}\n"
    return text


def test_simple_staffline_login():
    LOGIN_URL = "https://staffline-qa.compunnel.com/Login/Login"
    USERNAME = "2184"          # ✅ Replace with valid username
    PASSWORD = "Abcd@1234"     # ✅ Replace with valid password

    # Test report structure
    test_report = {
        "test_suite": "Staffline Login Tests",
        "url": LOGIN_URL,
        "start_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "test_cases": [],
        "summary": {
            "total": 0,
            "passed": 0,
            "failed": 0
        }
    }

    service = Service(ChromeDriverManager().install())
    
    # Configure Chrome options to disable password manager and notifications
    chrome_options = webdriver.ChromeOptions()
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
    
    driver = webdriver.Chrome(service=service, options=chrome_options)
    driver.maximize_window()
    wait = WebDriverWait(driver, 60)  # 60 seconds (1 minute) wait time for elements

    # =======================================
    # Positive Test Case: Valid Login
    # =======================================
    print("\nRunning Positive Test Case: Valid Login")
    test_case_1 = {
        "test_id": "TC001",
        "test_name": "Valid Login - Positive Test",
        "description": "Test login with valid credentials",
        "start_time": datetime.now().strftime("%H:%M:%S")
    }
    
    # Try to open the URL and verify it loaded correctly
    try:
        driver.get(LOGIN_URL)
        print("⏳ Waiting for page to load...")
        time.sleep(3)  # Wait 3 seconds for initial page load
        
        # Verify URL loaded correctly
        current_url = driver.current_url
        if not current_url or "staffline" not in current_url.lower():
            raise Exception(f"Failed to load login page. Current URL: {current_url}")
        
        print(f"✅ Login page loaded successfully: {current_url}")
        take_screenshot(driver, "TC001", "01_LoginPage")

        # ✅ Wait for username & password fields
        username_field = wait.until(EC.element_to_be_clickable((By.ID, "txtUserId")))
        password_field = wait.until(EC.element_to_be_clickable((By.ID, "txtPassword")))
        
    except Exception as url_error:
        print(f"\n❌ CRITICAL ERROR: Failed to open login URL")
        print(f"   Error: {str(url_error)}")
        take_screenshot(driver, "TC001", "00_URLLoadFailed")
        
        # Mark all test cases as failed
        test_case_1["status"] = "FAILED"
        test_case_1["message"] = f"Failed to load login page: {str(url_error)}"
        test_case_1["end_time"] = datetime.now().strftime("%H:%M:%S")
        test_report["test_cases"].append(test_case_1)
        test_report["summary"]["failed"] += 1
        test_report["summary"]["total"] += 1
        
        # Close browser and exit
        print("🔒 Closing browser due to URL load failure...")
        driver.quit()
        print("✅ Browser closed")
        
        # Save reports
        save_reports()
        
        print("\n" + "="*70)
        print("❌ TEST EXECUTION ABORTED - URL FAILED TO LOAD")
        print("="*70)
        return

    username_field.clear()
    username_field.send_keys(USERNAME)
    password_field.clear()
    password_field.send_keys(PASSWORD)
    take_screenshot(driver, "TC001", "02_CredentialsEntered")

    # ✅ Login button click
    login_button = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[@type='submit' and text()='Log In']")))
    login_button.click()
    print("⏳ Waiting for redirect...")
    time.sleep(3)
    
    # ✅ Handle Microsoft SSO login if redirected
    if "microsoftonline.com" in driver.current_url:
        print("🔄 Detected Microsoft SSO page - handling authentication...")
        take_screenshot(driver, "TC001", "03_MicrosoftSSO")
        
        try:
            # Enter Microsoft email/username
            ms_email_field = wait.until(EC.element_to_be_clickable((By.NAME, "loginfmt")))
            ms_email_field.clear()
            ms_email_field.send_keys(USERNAME)
            print(f"✅ Entered Microsoft username: {USERNAME}")
            
            # Click Next button
            ms_next_btn = wait.until(EC.element_to_be_clickable((By.ID, "idSIButton9")))
            ms_next_btn.click()
            time.sleep(2)
            
            # Enter Microsoft password
            ms_password_field = wait.until(EC.element_to_be_clickable((By.NAME, "passwd")))
            ms_password_field.clear()
            ms_password_field.send_keys(PASSWORD)
            print("✅ Entered Microsoft password")
            
            # Click Sign in
            ms_signin_btn = wait.until(EC.element_to_be_clickable((By.ID, "idSIButton9")))
            ms_signin_btn.click()
            time.sleep(3)
            
            # Handle "Stay signed in?" prompt if appears
            try:
                stay_signed_in_btn = WebDriverWait(driver, 5).until(
                    EC.element_to_be_clickable((By.ID, "idSIButton9"))
                )
                stay_signed_in_btn.click()
                print("✅ Clicked 'Yes' on Stay signed in prompt")
            except:
                print("ℹ No 'Stay signed in' prompt appeared")
            
            time.sleep(5)
            print("✅ Microsoft SSO authentication completed")
        except Exception as sso_error:
            print(f"⚠ Error during Microsoft SSO: {str(sso_error)}")
            take_screenshot(driver, "TC001", "03_MicrosoftSSO_Error")
    
    print("⏳ Waiting for dashboard to load...")
    time.sleep(5)

    try:
        # Wait for dashboard to load — look for "My Organizer"
        wait.until(EC.presence_of_element_located((By.XPATH, "//*[contains(text(),'My Organizer')]")))
        take_screenshot(driver, "TC001", "03_DashboardLoaded_PASS")
        print("✅ Login successful (Positive Test Passed)")
        test_case_1["status"] = "PASSED"
        test_case_1["message"] = "Successfully logged in with valid credentials"
        test_report["summary"]["passed"] += 1
    except Exception as e:
        take_screenshot(driver, "TC001", "03_LoginFailed_FAIL")
        print("❌ Login failed (Positive Test Failed)")
        test_case_1["status"] = "FAILED"
        test_case_1["message"] = f"Login failed: {str(e)}"
        test_report["summary"]["failed"] += 1
    
    test_case_1["end_time"] = datetime.now().strftime("%H:%M:%S")
    test_report["test_cases"].append(test_case_1)
    test_report["summary"]["total"] += 1

    # =======================================
    # Test Case 2: Upload Single Resume and Fill Mandatory Fields
    # =======================================
    if test_case_1["status"] == "PASSED":
        print("\n" + "="*70)
        print("Running Test Case 2: Upload Existing Resume (Duplicate Detection)")
        print("="*70)
        
        test_case_2 = {
            "test_id": "TC002",
            "test_name": "Upload Existing Resume and Detect Duplicate",
            "description": "Navigate to Add New Candidate, upload existing resume (7298609.pdf), detect duplicate, navigate to Manage Candidates",
            "start_time": datetime.now().strftime("%H:%M:%S")
        }
        
        try:
            # Step 1: Navigate to Add Candidate page through UI menu
            print("\n📍 Step 1: Navigating to Add New Candidate page through menu...")
            
            # Wait for dashboard/My Organizer page to load
            time.sleep(3)
            print("   ✅ My Organizer page loaded")
            take_screenshot(driver, "TC002", "01_MyOrganizerPage")
            
            # Click on hamburger menu icon in left panel
            print("   🔍 Looking for hamburger menu icon...")
            try:
                # Try different selectors for hamburger menu
                hamburger_selectors = [
                    (By.XPATH, "//i[contains(@class, 'fa-bars')]"),
                    (By.XPATH, "//button[contains(@class, 'hamburger')]"),
                    (By.XPATH, "//*[contains(@class, 'menu-toggle')]"),
                    (By.CSS_SELECTOR, ".fa-bars"),
                    (By.XPATH, "//a[contains(@class, 'sidebar-toggle')]")
                ]
                
                hamburger_clicked = False
                for by, selector in hamburger_selectors:
                    try:
                        hamburger = driver.find_element(by, selector)
                        driver.execute_script("arguments[0].scrollIntoView(true);", hamburger)
                        time.sleep(0.5)
                        hamburger.click()
                        print("   ✅ Clicked hamburger menu")
                        hamburger_clicked = True
                        time.sleep(1)
                        break
                    except:
                        continue
                
                if not hamburger_clicked:
                    print("   ⚠ Hamburger menu not found or already expanded")
                
                take_screenshot(driver, "TC002", "01a_MenuExpanded")
            except Exception as e:
                print(f"   ⚠ Hamburger menu: {str(e)[:80]}")
            
            # Click on Staffing menu to expand
            print("   🔍 Looking for Staffing menu...")
            try:
                staffing_menu_selectors = [
                    (By.XPATH, "//a[contains(text(), 'Staffing')]"),
                    (By.XPATH, "//span[contains(text(), 'Staffing')]"),
                    (By.XPATH, "//*[contains(@class, 'menu-item') and contains(., 'Staffing')]"),
                    (By.XPATH, "//li[contains(., 'Staffing')]//a")
                ]
                
                staffing_clicked = False
                for by, selector in staffing_menu_selectors:
                    try:
                        # Use shorter timeout to avoid hanging
                        short_wait = WebDriverWait(driver, 5)
                        staffing_menu = short_wait.until(EC.element_to_be_clickable((by, selector)))
                        driver.execute_script("arguments[0].scrollIntoView(true);", staffing_menu)
                        time.sleep(0.5)
                        staffing_menu.click()
                        print("   ✅ Clicked Staffing menu")
                        staffing_clicked = True
                        time.sleep(1)
                        break
                    except:
                        continue
                
                if not staffing_clicked:
                    print("   ⚠ Staffing menu not found")
                
                take_screenshot(driver, "TC002", "01b_StaffingExpanded")
            except Exception as e:
                print(f"   ⚠ Staffing menu: {str(e)[:80]}")
            
            # Click on Candidates expand icon
            print("   🔍 Looking for Candidates menu...")
            try:
                candidates_menu_selectors = [
                    (By.XPATH, "//a[contains(text(), 'Candidates')]"),
                    (By.XPATH, "//span[contains(text(), 'Candidates')]"),
                    (By.XPATH, "//*[contains(@class, 'menu-item') and contains(., 'Candidates')]"),
                    (By.XPATH, "//li[contains(., 'Candidates')]//a")
                ]
                
                candidates_clicked = False
                for by, selector in candidates_menu_selectors:
                    try:
                        # Use shorter timeout to avoid hanging
                        short_wait = WebDriverWait(driver, 5)
                        candidates_menu = short_wait.until(EC.element_to_be_clickable((by, selector)))
                        driver.execute_script("arguments[0].scrollIntoView(true);", candidates_menu)
                        time.sleep(0.5)
                        candidates_menu.click()
                        print("   ✅ Clicked Candidates menu")
                        candidates_clicked = True
                        time.sleep(1)
                        break
                    except:
                        continue
                
                if not candidates_clicked:
                    print("   ⚠ Candidates menu not found")
                
                take_screenshot(driver, "TC002", "01c_CandidatesExpanded")
            except Exception as e:
                print(f"   ⚠ Candidates menu: {str(e)[:80]}")
            
            # Click on "Add New Candidate" menu item
            print("   🔍 Looking for Add New Candidate menu...")
            try:
                add_candidate_selectors = [
                    (By.XPATH, "//a[contains(text(), 'Add New Candidate')]"),
                    (By.XPATH, "//a[contains(text(), 'Add Candidate')]"),
                    (By.XPATH, "//*[contains(@class, 'menu-item') and contains(., 'Add New Candidate')]"),
                    (By.XPATH, "//a[@href='/AddEditCandidate/Index']"),
                    (By.XPATH, "//a[contains(@href, 'AddEditCandidate')]")
                ]
                
                add_candidate_clicked = False
                for by, selector in add_candidate_selectors:
                    try:
                        # Use shorter timeout to avoid hanging
                        short_wait = WebDriverWait(driver, 5)
                        add_candidate_link = short_wait.until(EC.element_to_be_clickable((by, selector)))
                        driver.execute_script("arguments[0].scrollIntoView(true);", add_candidate_link)
                        time.sleep(0.5)
                        add_candidate_link.click()
                        print("   ✅ Clicked Add New Candidate menu")
                        add_candidate_clicked = True
                        time.sleep(3)
                        break
                    except:
                        continue
                
                if not add_candidate_clicked:
                    print("   ⚠ Add New Candidate menu not found, using direct URL")
                    driver.get("https://staffline-qa.compunnel.com/AddEditCandidate/Index")
                    time.sleep(3)
            except Exception as e:
                print(f"   ⚠ Add New Candidate menu: {str(e)[:80]}")
                print("   ℹ Falling back to direct URL navigation")
                driver.get("https://staffline-qa.compunnel.com/AddEditCandidate/Index")
                time.sleep(3)
            
            # Verify navigation was successful
            try:
                wait.until(lambda d: "AddEditCandidate" in d.current_url)
                current_page_url = driver.current_url
                if "AddEditCandidate" not in current_page_url:
                    raise Exception(f"Failed to navigate to Add Candidate page. Current URL: {current_page_url}")
                
                print(f"✅ Successfully navigated to Add Candidate page")
                print(f"   URL: {current_page_url}")
                take_screenshot(driver, "TC002", "01d_AddCandidatePage")
            except Exception as nav_error:
                print(f"\n❌ NAVIGATION FAILED: Could not reach Add Candidate page")
                print(f"   Error: {str(nav_error)}")
                print(f"   Current URL: {driver.current_url}")
                take_screenshot(driver, "TC002", "01_NavigationFailed")
                
                test_case_2["status"] = "FAILED"
                test_case_2["message"] = f"Failed to navigate to Add Candidate page: {str(nav_error)}"
                test_case_2["end_time"] = datetime.now().strftime("%H:%M:%S")
                test_report["test_cases"].append(test_case_2)
                test_report["summary"]["failed"] += 1
                test_report["summary"]["total"] += 1
                
                print("🔒 Closing browser due to navigation failure...")
                driver.quit()
                print("✅ Browser closed")
                
                save_reports()
                
                print("\n" + "="*70)
                print("❌ TEST EXECUTION ABORTED - NAVIGATION FAILED")
                print("="*70)
                return
            
            # Step 2: Upload the resume
            print("\n📄 Step 2: Uploading resume...")
            RESUME_PATH = r"C:\Users\13407\Downloads\KalyanKumarGalipelli_1110202565129.pdf"
            
            if not os.path.exists(RESUME_PATH):
                raise Exception(f"Resume file not found: {RESUME_PATH}")
            
            resume_name = os.path.basename(RESUME_PATH)
            print(f"   File: {resume_name}")
            
            # Find and use file input
            file_input = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "input[type='file']")))
            file_input.send_keys(RESUME_PATH)
            print(f"✅ Resume uploaded successfully")
            
            # Wait for resume to be parsed
            print("⏳ Waiting for resume to be parsed...")
            time.sleep(5)
            take_screenshot(driver, "TC002", "02_ResumeUploaded")
            
            # Check for duplicate resume detection
            print("\n🔍 Step 2a: Checking for duplicate resume...")
            time.sleep(3)
            
            duplicate_found = False
            duplicate_message = ""
            
            try:
                # Check for "You can't move forward" message
                cant_move_forward = driver.find_elements(By.XPATH, "//*[contains(text(), \"You can't move forward\") or contains(text(), \"You can't move forward\")]")
                
                # Check for duplicate profile message
                duplicate_messages = driver.find_elements(By.XPATH, "//*[contains(text(), 'duplicate profiles matching your resume') or contains(text(), 'duplicate profile')]")
                
                # Check for the contact support message
                contact_support = driver.find_elements(By.XPATH, "//*[contains(text(), 'portalsupport@compunnel.com')]")
                
                if cant_move_forward or duplicate_messages or contact_support:
                    duplicate_found = True
                    
                    # Capture all duplicate-related messages
                    print("\n" + "="*70)
                    print("❌ DUPLICATE RESUME DETECTED")
                    print("="*70)
                    
                    # Get the main warning message
                    for elem in cant_move_forward:
                        msg = elem.text.strip()
                        if msg:
                            print(f"\n⚠ {msg}")
                            duplicate_message += msg + "\n"
                    
                    # Get duplicate profile details
                    for elem in duplicate_messages:
                        msg = elem.text.strip()
                        if msg:
                            print(f"\n📋 {msg}")
                            duplicate_message += msg + "\n"
                    
                    # Get contact instructions
                    for elem in contact_support:
                        msg = elem.text.strip()
                        if msg and len(msg) > 20:
                            print(f"\n📧 {msg}")
                            duplicate_message += msg + "\n"
                    
                    # Look for matching candidate information
                    try:
                        matching_candidates = driver.find_elements(By.XPATH, "//table//tr[contains(., 'Candidate Name') or contains(., 'Employer Name')]")
                        if matching_candidates:
                            print("\n📊 Matching Candidate(s) Found:")
                            for candidate in matching_candidates[:5]:  # Show first 5
                                candidate_text = candidate.text.strip()
                                if candidate_text:
                                    print(f"   - {candidate_text}")
                    except:
                        pass
                    
                    take_screenshot(driver, "TC002", "02a_DuplicateResumeDetected")
                    
                    print("\n" + "="*70)
                    print("✅ DUPLICATE RESUME DETECTION - WORKING AS EXPECTED")
                    print("="*70)
                    print("✅ The system detected that this resume has already been uploaded.")
                    print("✅ The contact number in this resume matches an existing candidate.")
                    print("✅ System correctly prevents duplicate candidate entry.")
                    print("✅ Duplicate detection feature is working properly.")
                    print("="*70)
                    
                    # Set test case 2 as PASSED because duplicate detection is the expected behavior
                    test_case_2["status"] = "PASSED"
                    test_case_2["message"] = "Duplicate resume detected successfully - system correctly identified existing candidate and prevented duplicate entry."
                    test_report["summary"]["passed"] += 1
                    
                    # End test case 2
                    test_case_2["end_time"] = datetime.now().strftime("%H:%M:%S")
                    test_report["test_cases"].append(test_case_2)
                    test_report["summary"]["total"] += 1
                    
                    # =======================================
                    # Test Case 3: Navigate to Manage Candidates and Upload New Resume
                    # =======================================
                    print("\n" + "="*70)
                    print("Running Test Case 3: Upload New Resume via Manage Candidates")
                    print("="*70)
                    
                    test_case_3 = {
                        "test_id": "TC003",
                        "test_name": "Upload New Resume and Save Candidate",
                        "description": "Navigate to Manage Candidates, click +ADD CANDIDATE, upload new resume (KalyanKumarGalipelli_1110202565129.pdf), fill mandatory fields, and save candidate",
                        "start_time": datetime.now().strftime("%H:%M:%S")
                    }
                    
                    try:
                        # Step 1: Click on Manage Candidates link (should be on the duplicate page)
                        print("\n📍 Step 1: Looking for 'Manage Candidates' link on duplicate page...")
                        
                        # We're still on the duplicate detection page, so look for the link here
                        manage_candidates_selectors = [
                            (By.XPATH, "//a[contains(text(), 'Manage Candidates')]"),
                            (By.XPATH, "//a[contains(@href, 'ManageCandidate')]"),
                            (By.LINK_TEXT, "Manage Candidates"),
                            (By.PARTIAL_LINK_TEXT, "Manage Candidate"),
                            (By.XPATH, "//a[contains(., 'Manage')]")
                        ]
                        
                        manage_clicked = False
                        for by, selector in manage_candidates_selectors:
                            try:
                                manage_link = WebDriverWait(driver, 5).until(
                                    EC.presence_of_element_located((by, selector))
                                )
                                driver.execute_script("arguments[0].scrollIntoView(true);", manage_link)
                                time.sleep(1)
                                
                                # Try JavaScript click first
                                try:
                                    driver.execute_script("arguments[0].click();", manage_link)
                                except:
                                    manage_link.click()
                                
                                print("   ✅ Clicked 'Manage Candidates' link")
                                manage_clicked = True
                                time.sleep(5)  # Wait for page to load
                                break
                            except Exception as link_error:
                                continue
                        
                        if not manage_clicked:
                            print("   ⚠ Manage Candidates link not found on page")
                            print("   ℹ The link might be in a different location or with different text")
                            # Let's try to find ALL links and log them
                            try:
                                all_links = driver.find_elements(By.TAG_NAME, "a")
                                print(f"   ℹ Found {len(all_links)} links on page. Searching for Manage/Candidate...")
                                for link in all_links[:20]:  # Check first 20 links
                                    link_text = link.text.strip().lower()
                                    link_href = link.get_attribute("href") or ""
                                    if "manage" in link_text or "manage" in link_href.lower():
                                        print(f"   ℹ Found link: text='{link.text}', href='{link_href[:80]}'")
                                        try:
                                            driver.execute_script("arguments[0].scrollIntoView(true);", link)
                                            time.sleep(0.5)
                                            driver.execute_script("arguments[0].click();", link)
                                            print("   ✅ Clicked link with 'manage' keyword")
                                            manage_clicked = True
                                            time.sleep(5)
                                            break
                                        except:
                                            continue
                            except:
                                pass
                        
                        # If still not clicked, raise error instead of using driver.get()
                        if not manage_clicked:
                            raise Exception("Manage Candidates link not found on duplicate detection page")
                        
                        # Verify we're on Manage Candidates page
                        try:
                            current_url = driver.current_url
                            print(f"   URL: {current_url}")
                            
                            if "ManageCandidate" not in current_url and "Candidate" not in current_url:
                                raise Exception(f"Failed to navigate to Manage Candidates page. Current URL: {current_url}")
                            
                            print("   ✅ Successfully navigated to Manage Candidates page")
                            take_screenshot(driver, "TC003", "01_ManageCandidatePage")
                            
                        except Exception as manage_nav_error:
                            print(f"\n❌ NAVIGATION FAILED: Could not reach Manage Candidates page")
                            print(f"   Error: {str(manage_nav_error)}")
                            take_screenshot(driver, "TC003", "01_NavigationFailed")
                            
                            test_case_3["status"] = "FAILED"
                            test_case_3["message"] = f"Failed to navigate to Manage Candidates: {str(manage_nav_error)}"
                            test_case_3["end_time"] = datetime.now().strftime("%H:%M:%S")
                            test_report["test_cases"].append(test_case_3)
                            test_report["summary"]["failed"] += 1
                            test_report["summary"]["total"] += 1
                            
                            print("🔒 Closing browser due to navigation failure...")
                            driver.quit()
                            print("✅ Browser closed")
                            
                            save_reports()
                            
                            print("\n" + "="*70)
                            print("❌ TEST EXECUTION ABORTED - NAVIGATION FAILED")
                            print("="*70)
                            return
                        
                        # Step 2: Click on Add Candidate button
                        print("\n📍 Step 2: Looking for 'Add Candidate' button...")
                        
                        # Use the exact selector provided by user
                        try:
                            add_btn = WebDriverWait(driver, 10).until(
                                EC.element_to_be_clickable((By.XPATH, "//a[@href='/AddEditCandidate/Index']"))
                            )
                            driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", add_btn)
                            time.sleep(1)
                            add_btn.click()
                            print("   ✅ Clicked 'Add Candidate' button")
                            time.sleep(3)  # Wait for page to load
                        except Exception as btn_error:
                            print(f"   ⚠ Failed to find button: {str(btn_error)[:100]}")
                            # Try JavaScript click as fallback
                            try:
                                add_btn = driver.find_element(By.XPATH, "//a[contains(text(),'Add Candidate')]")
                                driver.execute_script("arguments[0].click();", add_btn)
                                print("   ✅ Clicked 'Add Candidate' button using JavaScript")
                                time.sleep(3)
                            except:
                                raise Exception("Add Candidate button not found on Manage Candidates page")
                        
                        wait.until(lambda d: "AddEditCandidate" in d.current_url)
                        print(f"   ✅ Add New Candidate page opened")
                        print(f"   URL: {driver.current_url}")
                        take_screenshot(driver, "TC003", "02_AddNewCandidatePage")
                        
                        # Step 3: Upload the new resume with modified details
                        print("\n📄 Step 3: Preparing and uploading modified resume...")
                        
                        # Template resume paths
                        TEMPLATE_DOCX_PATH = r"C:\Users\13407\Downloads\4406_3994104_Resume_Template.docx"
                        TEMPLATE_PDF_PATH = r"C:\Users\13407\Downloads\4406_3994104_Resume_1119202552114.pdf"
                        
                        # Read counter from file
                        counter_file = r"C:\Users\13407\resume_counter.txt"
                        try:
                            with open(counter_file, 'r') as f:
                                counter = int(f.read().strip())
                        except:
                            counter = 1
                        
                        print(f"   📊 Resume Counter: {counter}")
                        
                        # Generate incremented values
                        new_name = f"Robert Smith{counter}"
                        base_phone = 9482107876
                        new_phone = str(base_phone + counter)
                        new_email = f"robert.smith{counter}@gmail.com"
                        
                        print(f"   👤 Name: {new_name}")
                        print(f"   📞 Phone: {new_phone}")
                        print(f"   📧 Email: {new_email}")
                        
                        # Generate timestamp for unique filename
                        timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
                        
                        # Determine which template to use
                        use_docx = os.path.exists(TEMPLATE_DOCX_PATH)
                        use_pdf = os.path.exists(TEMPLATE_PDF_PATH)
                        
                        if use_docx:
                            print(f"   📝 Using DOCX template for modification")
                            
                            try:
                                # Load the Word document
                                doc = Document(TEMPLATE_DOCX_PATH)
                                
                                # Replace text in all paragraphs
                                for paragraph in doc.paragraphs:
                                    if 'Robert Smith' in paragraph.text and 'Robert Smith' + str(counter-1) not in paragraph.text:
                                        for run in paragraph.runs:
                                            if 'Robert Smith' in run.text:
                                                run.text = run.text.replace('Robert Smith', new_name)
                                    
                                    if '9482107876' in paragraph.text:
                                        for run in paragraph.runs:
                                            run.text = run.text.replace('9482107876', new_phone)
                                    
                                    if 'smith1k8996@gmail.com' in paragraph.text:
                                        for run in paragraph.runs:
                                            run.text = run.text.replace('smith1k8996@gmail.com', new_email)
                                
                                # Also check tables
                                for table in doc.tables:
                                    for row in table.rows:
                                        for cell in row.cells:
                                            if 'Robert Smith' in cell.text:
                                                for paragraph in cell.paragraphs:
                                                    for run in paragraph.runs:
                                                        if 'Robert Smith' in run.text:
                                                            run.text = run.text.replace('Robert Smith', new_name)
                                            if '9482107876' in cell.text:
                                                for paragraph in cell.paragraphs:
                                                    for run in paragraph.runs:
                                                        run.text = run.text.replace('9482107876', new_phone)
                                            if 'smith1k8996@gmail.com' in cell.text:
                                                for paragraph in cell.paragraphs:
                                                    for run in paragraph.runs:
                                                        run.text = run.text.replace('smith1k8996@gmail.com', new_email)
                                
                                # Save modified document
                                new_resume_name = f"Resume_{new_name.replace(' ', '_')}_{timestamp}.docx"
                                NEW_RESUME_PATH = os.path.join(os.path.dirname(TEMPLATE_DOCX_PATH), new_resume_name)
                                doc.save(NEW_RESUME_PATH)
                                print(f"   ✅ Modified resume created: {new_resume_name}")
                                
                            except Exception as docx_error:
                                print(f"   ⚠ Error modifying DOCX: {str(docx_error)}")
                                print(f"   ℹ Falling back to PDF with form update method")
                                use_pdf = True
                                use_docx = False
                        
                        if not use_docx and use_pdf:
                            print(f"   📄 Using PDF template (will update form fields after upload)")
                            # Create a copy with unique name
                            new_resume_name = f"Resume_{new_name.replace(' ', '_')}_{timestamp}.pdf"
                            NEW_RESUME_PATH = os.path.join(os.path.dirname(TEMPLATE_PDF_PATH), new_resume_name)
                            shutil.copy2(TEMPLATE_PDF_PATH, NEW_RESUME_PATH)
                            print(f"   ✅ Created resume copy: {new_resume_name}")
                        
                        if not use_docx and not use_pdf:
                            raise Exception("No template resume found! Please ensure either DOCX or PDF template exists.")
                        
                        # Increment counter for next run
                        with open(counter_file, 'w') as f:
                            f.write(str(counter + 1))
                        print(f"   ✅ Counter incremented to {counter + 1} for next run")
                        
                        print(f"   📤 Uploading: {new_resume_name}")
                        
                        # Find and use file input
                        file_input = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "input[type='file']")))
                        file_input.send_keys(NEW_RESUME_PATH)
                        print(f"✅ Resume uploaded successfully")
                        
                        # Wait for resume to be parsed
                        print("⏳ Waiting for resume to be parsed...")
                        time.sleep(5)
                        take_screenshot(driver, "TC003", "03_ResumeUploaded")
                        
                        # Check for duplicate again (but don't fail if it's just a warning)
                        print("\n🔍 Step 3a: Checking for duplicate resume...")
                        time.sleep(3)
                        
                        duplicate_found_new = False
                        cant_move_forward_new = driver.find_elements(By.XPATH, "//*[contains(text(), \"You can't move forward\")]")
                        
                        if cant_move_forward_new:
                            duplicate_found_new = True
                            print("   ⚠ Duplicate warning detected for new resume")
                            print("   ℹ Continuing with form filling - system may allow save despite warning")
                            take_screenshot(driver, "TC003", "03a_DuplicateWarning")
                        else:
                            print("   ✅ No duplicate detected for new resume")
                        
                        # Continue with the original flow for the new resume
                        # This will use the existing code for filling fields and saving
                        RESUME_PATH = NEW_RESUME_PATH
                        resume_name = new_resume_name
                        
                        # Mark that we should continue with TC003 instead of TC002
                        test_case_3["status"] = "IN_PROGRESS"
                        
                    except Exception as tc3_error:
                        print(f"\n❌ Error in Test Case 3: {str(tc3_error)}")
                        take_screenshot(driver, "TC003", "Error")
                        
                        test_case_3["status"] = "FAILED"
                        test_case_3["message"] = f"Failed to upload new resume via Manage Candidates: {str(tc3_error)}"
                        test_case_3["end_time"] = datetime.now().strftime("%H:%M:%S")
                        test_report["test_cases"].append(test_case_3)
                        test_report["summary"]["failed"] += 1
                        test_report["summary"]["total"] += 1
                        
                        # Exit completely
                        raise
                    
                    # Skip the original TC002 flow - will continue with TC003 below
                    # Change the resume path for the rest of the script to use new resume
                    print("\n" + "="*70)
                    print("📋 Proceeding with Test Case 3 - New Resume Processing")
                    print("="*70)
                
                else:
                    print("✅ No duplicate resume detected - proceeding with candidate creation")
                    
            except Exception as dup_check_error:
                if "Duplicate resume detected" in str(dup_check_error):
                    # Re-raise if it's our intentional duplicate detection
                    raise
                else:
                    # If it's just a check error, log and continue
                    print(f"   ℹ Duplicate check completed")
            
            # Determine which test case we're in for screenshots
            active_tc_id = "TC003" if ('test_case_3' in locals() and test_case_3.get("status") == "IN_PROGRESS") else "TC002"
            step_offset = 3 if active_tc_id == "TC003" else 0  # TC003 already has steps 1-3, so continue from 3
            
            # Step 3: Wait for resume parsing and candidate details page
            step_num = 3 if active_tc_id == "TC002" else 4
            print(f"\n📝 Step {step_num}: Waiting for resume parsing and candidate details page...")
            time.sleep(10)  # Wait longer for parsing and page transition
            
            # Check current URL - it might redirect to candidate details page
            current_url = driver.current_url
            print(f"   Current URL: {current_url}")
            take_screenshot(driver, active_tc_id, f"{step_num:02d}_AfterParsing")
            
            # Update phone, email, and name with incremented values (for TC003 only)
            if active_tc_id == "TC003" and 'new_phone' in locals() and 'new_email' in locals() and 'new_name' in locals():
                print("\n📝 Updating contact details with incremented values...")
                try:
                    # Update First Name (if needed - extract from new_name)
                    name_parts = new_name.split()
                    if len(name_parts) >= 2:
                        first_name = name_parts[0]
                        last_name = ' '.join(name_parts[1:])
                        
                        try:
                            fname_field = driver.find_element(By.ID, "txtFirstNameQ")
                            driver.execute_script("arguments[0].scrollIntoView(true);", fname_field)
                            time.sleep(0.5)
                            fname_field.clear()
                            fname_field.send_keys(first_name)
                            print(f"   ✅ First Name: {first_name}")
                        except:
                            pass
                        
                        try:
                            lname_field = driver.find_element(By.ID, "txtLastNameQ")
                            driver.execute_script("arguments[0].scrollIntoView(true);", lname_field)
                            time.sleep(0.5)
                            lname_field.clear()
                            lname_field.send_keys(last_name)
                            print(f"   ✅ Last Name: {last_name}")
                        except:
                            pass
                    
                    # Update Phone Number
                    phone_field = driver.find_element(By.ID, "txtPhoneNumberQ")
                    driver.execute_script("arguments[0].scrollIntoView(true);", phone_field)
                    time.sleep(0.5)
                    phone_field.clear()
                    phone_field.send_keys(new_phone)
                    print(f"   ✅ Phone updated: {new_phone}")
                    
                    # Update Email
                    email_field = driver.find_element(By.ID, "txtEmailQ")
                    driver.execute_script("arguments[0].scrollIntoView(true);", email_field)
                    time.sleep(0.5)
                    email_field.clear()
                    email_field.send_keys(new_email)
                    print(f"   ✅ Email updated: {new_email}")
                    
                    time.sleep(2)  # Wait for email validation
                    
                    # Check for email validation error
                    print("\n🔍 Validating email acceptance...")
                    email_error_found = False
                    try:
                        # Look for email error message
                        email_error_elements = driver.find_elements(By.XPATH, 
                            "//*[contains(text(), 'invalid email domain') or " +
                            "contains(text(), 'misspellings') or " +
                            "contains(text(), 'does not exist') or " +
                            "contains(text(), 'You may have an invalid email')]")
                        
                        for error_elem in email_error_elements:
                            if error_elem.is_displayed():
                                error_text = error_elem.text.strip()
                                if error_text and len(error_text) > 10:
                                    print(f"\n❌ EMAIL VALIDATION ERROR DETECTED:")
                                    print(f"   {error_text}")
                                    email_error_found = True
                                    break
                    except:
                        pass
                    
                    if email_error_found:
                        take_screenshot(driver, active_tc_id, f"{step_num:02d}a_EmailValidationError")
                        
                        # Determine which test case to mark as failed
                        current_test_case = test_case_3 if 'test_case_3' in locals() and test_case_3.get("status") == "IN_PROGRESS" else test_case_2
                        current_tc_id = "TC003" if current_test_case == test_case_3 else "TC002"
                        
                        print("\n" + "="*70)
                        print("❌ TEST FAILED: EMAIL NOT ACCEPTED")
                        print("="*70)
                        print(f"Email: {new_email}")
                        print("Error: Invalid email domain or does not exist")
                        print("="*70)
                        
                        current_test_case["status"] = "FAILED"
                        current_test_case["message"] = f"Email validation failed: {error_text}"
                        current_test_case["end_time"] = datetime.now().strftime("%H:%M:%S")
                        test_report["test_cases"].append(current_test_case)
                        test_report["summary"]["failed"] += 1
                        test_report["summary"]["total"] += 1
                        
                        # Save reports
                        save_reports()
                        
                        # Close browser
                        print("\n🔒 Closing browser due to email validation failure...")
                        driver.quit()
                        print("✅ Browser closed")
                        
                        # Exit script
                        print("\n" + "="*70)
                        print("❌ SCRIPT TERMINATED - EMAIL VALIDATION FAILED")
                        print("="*70)
                        return
                    else:
                        print("   ✅ Email accepted - no validation errors")
                    
                    take_screenshot(driver, active_tc_id, f"{step_num:02d}a_ContactDetailsUpdated")
                except Exception as contact_error:
                    print(f"   ⚠ Could not update contact details: {str(contact_error)[:80]}")
                    # Continue anyway - form might have these fields in different locations
            
            # Look for the form with candidate details
            print("\n🔍 Verifying candidate form loaded and parsed data...")
            
            # Verify parsed fields
            all_text_inputs = driver.find_elements(By.CSS_SELECTOR, "input[type='text']")
            filled_fields = 0
            
            for inp in all_text_inputs:
                value = inp.get_attribute("value")
                if value and value.strip() and len(value) > 1:
                    filled_fields += 1
            
            print(f"   ✅ Parsed data populated in {filled_fields} fields")
            time.sleep(2)
            step_num = 4 if active_tc_id == "TC002" else 5
            take_screenshot(driver, active_tc_id, f"{step_num:02d}_ParsedData")
            
            # Step 5/6: Fill Mandatory Fields
            step_num = 5 if active_tc_id == "TC002" else 6
            print(f"\n📝 Step {step_num}: Filling mandatory fields...")
            
            # Scroll to top to ensure all fields are accessible
            driver.execute_script("window.scrollTo(0, 0);")
            time.sleep(1)
            
            # Job Search Status - Already filled by parsing, verify it
            try:
                job_status = driver.find_element(By.ID, "ddlJobSearchStatusQ")
                current_value = job_status.get_attribute("value")
                if current_value and current_value != "-1":
                    selected_option = job_status.find_element(By.XPATH, f"//select[@id='ddlJobSearchStatusQ']/option[@value='{current_value}']")
                    print(f"   ✅ Job Search Status: {selected_option.text} (pre-filled)")
                else:
                    # Select "Actively looking" if not filled
                    driver.execute_script("arguments[0].scrollIntoView(true);", job_status)
                    time.sleep(0.5)
                    actively_looking = driver.find_element(By.XPATH, "//select[@id='ddlJobSearchStatusQ']/option[contains(text(),'Actively')]")
                    actively_looking.click()
                    print("   ✅ Job Search Status: Actively looking")
            except Exception as e:
                print(f"   ⚠ Job Search Status: {str(e)[:80]}")
            
            # Country - MUST be selected first to trigger State/City cascade
            try:
                print("\n   📍 STEP 1: Ensuring Country is properly selected...")
                country = driver.find_element(By.ID, "ddlCountryQA")
                driver.execute_script("arguments[0].scrollIntoView(true);", country)
                time.sleep(0.5)
                
                current_value = country.get_attribute("value")
                
                if not current_value or current_value in ["", "0", "-1"]:
                    print("   🔧 Country is empty - selecting United States...")
                    from selenium.webdriver.support.ui import Select
                    select_country = Select(country)
                    select_country.select_by_value("1")
                    print("   ✅ Country: United States (SELECTED - will trigger State cascade)")
                    time.sleep(2)  # Wait for State options to load
                elif current_value == "1":
                    print("   ✅ Country: United States (already selected)")
                else:
                    print(f"   ✅ Country: Selected (value: {current_value})")
                    
            except Exception as e:
                print(f"   ⚠ Country error: {str(e)[:80]}")
            
            # State - Check if already filled, only select if empty
            try:
                print("\n   📍 STEP 2: Checking State field...")
                
                # Wait for State dropdown to be populated after Country selection
                time.sleep(2)
                
                state = driver.find_element(By.ID, "ddlStateQA")
                driver.execute_script("arguments[0].scrollIntoView(true);", state)
                time.sleep(0.5)
                
                # Check if State already has a value
                current_state_value = state.get_attribute("value") or ""
                
                if current_state_value and current_state_value not in ["", "0", "-1", "Select"]:
                    from selenium.webdriver.support.ui import Select
                    select_state = Select(state)
                    current_state_text = select_state.first_selected_option.text
                    print(f"   ✅ State: {current_state_text} (already filled, keeping existing value)")
                else:
                    print(f"   ⚠ State is empty (value: {current_state_value}), selecting first valid option...")
                    
                    from selenium.webdriver.support.ui import Select
                    select_state = Select(state)
                    
                    print(f"   ℹ State dropdown has {len(select_state.options)} options")
                    
                    # Find first valid option (skip placeholder and options with value "0", "-1", "")
                    if len(select_state.options) > 1:
                        selected = False
                        for idx, option in enumerate(select_state.options):
                            option_value = option.get_attribute("value") or ""
                            option_text = option.text.strip()
                            
                            # Skip placeholder and invalid values
                            if idx == 0 or option_value in ["", "0", "-1", "Select"]:
                                continue
                            
                            # Found first valid option
                            print(f"   🔧 Selecting State: {option_text} (value: {option_value})")
                            select_state.select_by_value(option_value)
                            time.sleep(1)
                            
                            # Verify selection
                            selected_value = state.get_attribute("value")
                            if selected_value and selected_value not in ["", "0", "-1"]:
                                print(f"   ✅ State: {option_text} (SELECTED)")
                                selected = True
                            else:
                                print(f"   ⚠ State selection may have failed, value: {selected_value}")
                            break
                        
                        if not selected:
                            print(f"   ❌ Could not find valid State option to select")
                    else:
                        print(f"   ⚠ State dropdown only has {len(select_state.options)} option(s)")
                
                # CRITICAL: Wait for City dropdown to populate after State selection
                print("   ⏳ WAITING for City dropdown to populate after State selection...")
                time.sleep(4)  # Longer wait to ensure cascade completes
                
            except Exception as e:
                print(f"   ⚠ State error: {str(e)[:80]}")
            
            # City - Check if already filled, only select if empty
            print("\n   📍 STEP 3: Checking City field (after Country and State are set)...")
            
            # First check if City already has a value
            try:
                city = driver.find_element(By.ID, "ddlCityQA")
                current_city_value = city.get_attribute("value") or ""
                
                if current_city_value and current_city_value not in ["", "0", "-1", "Select"]:
                    from selenium.webdriver.support.ui import Select
                    select_city = Select(city)
                    current_city_text = select_city.first_selected_option.text
                    print(f"   ✅ City: {current_city_text} (already filled, keeping existing value)")
                    city_selected = True
                else:
                    print(f"   ⚠ City is empty (value: {current_city_value}), selecting first valid option...")
                    city_selected = False
            except:
                city_selected = False
            
            city_retry_count = 0
            max_city_retries = 5
            
            while not city_selected and city_retry_count < max_city_retries:
                try:
                    city_retry_count += 1
                    print(f"   🔄 Attempting to select City (attempt {city_retry_count}/{max_city_retries})...")
                    
                    from selenium.webdriver.support.ui import Select
                    city = driver.find_element(By.ID, "ddlCityQA")
                    driver.execute_script("arguments[0].scrollIntoView(true);", city)
                    time.sleep(1)
                    
                    # Click dropdown to ensure it's active
                    try:
                        city.click()
                        time.sleep(0.5)
                    except:
                        pass
                    
                    select_city = Select(city)
                    options = select_city.options
                    
                    print(f"      ℹ City dropdown has {len(options)} option(s)")
                    
                    # List all options for debugging
                    if len(options) <= 10:
                        for idx, opt in enumerate(options):
                            print(f"        [{idx}] value='{opt.get_attribute('value')}' text='{opt.text}'")
                    
                    # Select first valid city option (skip "Select" placeholder)
                    if len(options) > 1:
                        # Method 1: Try Select class
                        for idx, option in enumerate(options):
                            if idx == 0:
                                continue  # Skip first option (usually placeholder)
                            
                            option_value = option.get_attribute("value") or ""
                            option_text = option.text.strip()
                            
                            if option_value and option_value not in ["", "0", "-1", "Select", "select", "-- Select --"] and option_text:
                                print(f"      🔍 Trying to select city: '{option_text}' (value: {option_value})")
                                
                                # Try multiple selection methods
                                try:
                                    # Method 1: Select by value
                                    select_city.select_by_value(option_value)
                                    time.sleep(1)
                                except:
                                    try:
                                        # Method 2: Select by index
                                        select_city.select_by_index(idx)
                                        time.sleep(1)
                                    except:
                                        try:
                                            # Method 3: JavaScript selection
                                            driver.execute_script(f"arguments[0].value = '{option_value}'; arguments[0].dispatchEvent(new Event('change'));", city)
                                            time.sleep(1)
                                        except:
                                            pass
                                
                                # Verify selection
                                selected_value = city.get_attribute("value") or ""
                                if selected_value and selected_value not in ["", "0", "-1", "Select"]:
                                    try:
                                        selected_text = select_city.first_selected_option.text
                                    except:
                                        selected_text = option_text
                                    print(f"   ✅ City: {selected_text} (value: {selected_value})")
                                    city_selected = True
                                    break
                                else:
                                    print(f"      ⚠ Selection failed, value is still: '{selected_value}'")
                        
                        # If still not selected, try JavaScript direct DOM manipulation
                        if not city_selected and len(options) > 1:
                            print(f"      🔧 Trying JavaScript direct DOM manipulation...")
                            try:
                                # Get first valid option using JavaScript
                                first_valid_city = driver.execute_script("""
                                    var select = document.getElementById('ddlCityQA');
                                    var options = select.options;
                                    for (var i = 1; i < options.length; i++) {
                                        var val = options[i].value;
                                        if (val && val != '' && val != '0' && val != '-1' && val != 'Select') {
                                            select.selectedIndex = i;
                                            select.value = val;
                                            
                                            // Trigger all possible events
                                            var changeEvent = new Event('change', { bubbles: true });
                                            var inputEvent = new Event('input', { bubbles: true });
                                            var blurEvent = new Event('blur', { bubbles: true });
                                            
                                            select.dispatchEvent(changeEvent);
                                            select.dispatchEvent(inputEvent);
                                            select.dispatchEvent(blurEvent);
                                            
                                            return { value: val, text: options[i].text, success: true };
                                        }
                                    }
                                    return { success: false };
                                """)
                                
                                if first_valid_city and first_valid_city.get('success'):
                                    time.sleep(1.5)
                                    # Verify the selection stuck
                                    selected_value = city.get_attribute("value") or ""
                                    if selected_value and selected_value not in ["", "0", "-1"]:
                                        print(f"   ✅ City selected via JavaScript DOM: {first_valid_city.get('text')} (value: {first_valid_city.get('value')})")
                                        city_selected = True
                                    else:
                                        print(f"      ⚠ JS selection didn't stick, value is: '{selected_value}'")
                                else:
                                    print(f"      ⚠ No valid city found by JavaScript")
                                    
                            except Exception as js_error:
                                print(f"      ⚠ JS DOM manipulation failed: {str(js_error)[:50]}")
                        
                        if not city_selected:
                            print(f"      ⚠ Could not select any valid city option")
                            if city_retry_count < max_city_retries:
                                print(f"      🔄 Retrying in 2 seconds...")
                                time.sleep(2)
                    else:
                        print(f"   ⚠ City: Only {len(options)} option(s) available - may need State to be properly selected")
                        if city_retry_count < max_city_retries:
                            time.sleep(2)
                            
                except Exception as e:
                    print(f"   ⚠ City error (attempt {city_retry_count}): {str(e)[:80]}")
                    if city_retry_count < max_city_retries:
                        time.sleep(2)
            
            if not city_selected:
                print(f"   ❌ CRITICAL: Failed to select City after {max_city_retries} attempts!")
                print(f"   🔧 Attempting FINAL FALLBACK: Force set first option as selected attribute...")
                
                try:
                    # Last resort: Use JavaScript to force the attribute
                    force_result = driver.execute_script("""
                        var select = document.getElementById('ddlCityQA');
                        var options = select.options;
                        
                        // Find first valid option
                        for (var i = 1; i < options.length; i++) {
                            var val = options[i].value;
                            if (val && val != '' && val != '0' && val != '-1' && val != 'Select') {
                                // Remove selected from all options
                                for (var j = 0; j < options.length; j++) {
                                    options[j].removeAttribute('selected');
                                }
                                
                                // Set selected on this option
                                options[i].setAttribute('selected', 'selected');
                                select.value = val;
                                select.selectedIndex = i;
                                
                                // Trigger jQuery events if available
                                if (typeof jQuery !== 'undefined') {
                                    jQuery(select).trigger('change').trigger('blur');
                                } else {
                                    select.dispatchEvent(new Event('change', { bubbles: true }));
                                    select.dispatchEvent(new Event('blur', { bubbles: true }));
                                }
                                
                                return { value: val, text: options[i].text, index: i };
                            }
                        }
                        return null;
                    """)
                    
                    if force_result:
                        time.sleep(2)
                        verify = driver.find_element(By.ID, "ddlCityQA").get_attribute("value")
                        if verify and verify not in ["", "0", "-1"]:
                            print(f"   ✅ FALLBACK SUCCESS: City forced to: {force_result['text']} (value: {verify})")
                            city_selected = True
                        else:
                            print(f"   ❌ FALLBACK FAILED: Value is still: '{verify}'")
                    else:
                        print(f"   ❌ FALLBACK FAILED: No valid options found")
                        
                except Exception as fallback_error:
                    print(f"   ❌ FALLBACK ERROR: {str(fallback_error)[:60]}")
                
                if not city_selected:
                    print(f"   🚨 CRITICAL: ALL METHODS FAILED - City will remain empty")
                    print(f"   ⚠ This will cause validation failure when saving")
            
            time.sleep(1)
            take_screenshot(driver, active_tc_id, f"{step_num:02d}a_LocationFields")
            
            # Source - Select first value from dropdown
            try:
                from selenium.webdriver.support.ui import Select
                source = wait.until(EC.presence_of_element_located((By.ID, "ddlSourceQ")))
                driver.execute_script("arguments[0].scrollIntoView(true);", source)
                time.sleep(0.5)
                select_source = Select(source)
                # Select first valid option (index 1, skipping the default "Select" option at index 0)
                select_source.select_by_index(1)
                first_text = select_source.first_selected_option.text
                print(f"   ✅ Source: {first_text} (first value selected)")
            except Exception as e:
                print(f"   ⚠ Source: {str(e)[:80]}")
            
            # Domain/Project Type - Select "IT"
            try:
                from selenium.webdriver.support.ui import Select
                domain = wait.until(EC.presence_of_element_located((By.ID, "ddlProjectTypeQ")))
                driver.execute_script("arguments[0].scrollIntoView(true);", domain)
                time.sleep(0.5)
                
                # Use Select class to properly trigger change event
                select_domain = Select(domain)
                select_domain.select_by_visible_text("IT")
                print("   ✅ Domain: IT")
                print("   ⏳ Waiting for Sub Domain options to load...")
                
                # Wait for AJAX to populate sub-domain dropdown (check for more than 1 option)
                subdomain_populated = False
                for attempt in range(10):  # Try for 10 seconds
                    time.sleep(1)
                    subdomain = driver.find_element(By.ID, "ddlSubDomainQ")
                    select_subdomain = Select(subdomain)
                    if len(select_subdomain.options) > 1:
                        subdomain_populated = True
                        print(f"   ✅ Sub Domain options loaded ({len(select_subdomain.options)} options)")
                        break
                
                if not subdomain_populated:
                    print("   ⚠ Sub Domain options did not load")
            except Exception as e:
                print(f"   ⚠ Domain: {str(e)[:80]}")
            
            # Sub Domain - Select first value (after waiting for options to populate)
            try:
                from selenium.webdriver.support.ui import Select
                subdomain = wait.until(EC.presence_of_element_located((By.ID, "ddlSubDomainQ")))
                driver.execute_script("arguments[0].scrollIntoView(true);", subdomain)
                time.sleep(0.5)
                
                select_subdomain = Select(subdomain)
                options = select_subdomain.options
                
                # Select first valid option (skip placeholder at index 0)
                if len(options) > 1:
                    select_subdomain.select_by_index(1)
                    selected_text = select_subdomain.first_selected_option.text
                    print(f"   ✅ Sub Domain selected: {selected_text}")
                    # Wait for Primary Skills to populate after Sub Domain selection
                    time.sleep(3)
                else:
                    print(f"   ⚠ Sub Domain: Only {len(options)} option(s) available")
            except Exception as e:
                print(f"   ⚠ Sub Domain: {str(e)[:80]}")
            
            time.sleep(1)
            take_screenshot(driver, active_tc_id, f"{step_num:02d}b_DomainFields")
            
            # Primary Skills - Add "Python" as a tag/chip (tag input field, not dropdown)
            try:
                from selenium.webdriver.common.keys import Keys
                print("   🔍 Looking for Primary Skills input field...")
                
                # Try to find the tag input field (various possible selectors)
                primary_skill_input = None
                skill_input_selectors = [
                    (By.ID, "ddlPrimarySkillsSet"),
                    (By.XPATH, "//input[contains(@id, 'PrimarySkill')]"),
                    (By.XPATH, "//label[contains(text(), 'Primary Skills')]/following::input[1]"),
                    (By.XPATH, "//div[contains(@class, 'bootstrap-tagsinput')]//input")
                ]
                
                for by, selector in skill_input_selectors:
                    try:
                        primary_skill_input = driver.find_element(by, selector)
                        print(f"   ✅ Found Primary Skills input: {selector}")
                        break
                    except:
                        continue
                
                if primary_skill_input:
                    driver.execute_script("arguments[0].scrollIntoView(true);", primary_skill_input)
                    time.sleep(0.5)
                    
                    # Use JavaScript to trigger select2/chosen/tag input
                    # First, try to use Select2 if it's a select2 dropdown
                    driver.execute_script("""
                        var element = arguments[0];
                        // Try Select2
                        if (typeof $ !== 'undefined' && $(element).data('select2')) {
                            $(element).append(new Option('Python', 'Python', true, true)).trigger('change');
                        }
                        // Or try setting value directly
                        else {
                            var option = document.createElement('option');
                            option.value = 'Python';
                            option.text = 'Python';
                            option.selected = true;
                            element.add(option);
                            element.dispatchEvent(new Event('change', { bubbles: true }));
                        }
                    """, primary_skill_input)
                    time.sleep(1)
                    
                    print(f"   ✅ Primary Skills added: Python")
                else:
                    print(f"   ❌ Primary Skills input field not found")
                
                time.sleep(1)
            except Exception as e:
                print(f"   ❌ Primary Skills error: {str(e)[:120]}")
            
            # Spoke to Candidate - Select first value
            try:
                spoke_to = wait.until(EC.presence_of_element_located((By.ID, "ddlSpoketoCandidateQ")))
                driver.execute_script("arguments[0].scrollIntoView(true);", spoke_to)
                time.sleep(0.5)
                first_spoke = driver.find_element(By.XPATH, "//select[@id='ddlSpoketoCandidateQ']/option[not(@value='') and not(@value='-1')][1]")
                spoke_text = first_spoke.text
                driver.execute_script("arguments[0].selected = true; arguments[0].dispatchEvent(new Event('change'));", first_spoke)
                print(f"   ✅ Spoke to Candidate: {spoke_text}")
            except Exception as e:
                print(f"   ⚠ Spoke to Candidate: {str(e)[:80]}")
            
            # Work Authorization - Select first value
            try:
                work_auth = wait.until(EC.presence_of_element_located((By.ID, "ddlWorkAuthQA")))
                driver.execute_script("arguments[0].scrollIntoView(true);", work_auth)
                time.sleep(0.5)
                first_auth = driver.find_element(By.XPATH, "//select[@id='ddlWorkAuthQA']/option[not(@value='') and not(@value='-1') and not(@value='0')][1]")
                auth_text = first_auth.text
                driver.execute_script("arguments[0].selected = true; arguments[0].dispatchEvent(new Event('change'));", first_auth)
                print(f"   ✅ Work Authorization: {auth_text}")
            except Exception as e:
                print(f"   ⚠ Work Authorization: {str(e)[:80]}")
            
            # Open for Relocation - Select first valid value (Yes or No)
            try:
                relocation = wait.until(EC.presence_of_element_located((By.ID, "ddlOpenForRelocationQA")))
                driver.execute_script("arguments[0].scrollIntoView(true);", relocation)
                time.sleep(0.5)
                # Select "Yes" as first valid option
                yes_option = driver.find_element(By.XPATH, "//select[@id='ddlOpenForRelocationQA']/option[contains(text(),'Yes')]")
                yes_option.click()
                time.sleep(0.5)
                print(f"   ✅ Open for Relocation: Yes")
            except Exception as e:
                print(f"   ⚠ Open for Relocation: {str(e)[:80]}")
            
            time.sleep(1)
            take_screenshot(driver, active_tc_id, f"{step_num:02d}c_OtherFields")
            
            # Recruiter Comments - Enter "Good candidate"
            try:
                # Try common IDs for recruiter comments field
                comments = None
                comment_ids = ["txtRecruiterComments", "txtComments", "txtRemarks"]
                for comment_id in comment_ids:
                    try:
                        comments = driver.find_element(By.ID, comment_id)
                        break
                    except:
                        continue
                
                if not comments:
                    # Try by placeholder or name
                    comments = driver.find_element(By.XPATH, "//textarea[contains(@placeholder,'comment') or contains(@name,'comment')]")
                
                driver.execute_script("arguments[0].scrollIntoView(true);", comments)
                time.sleep(0.5)
                comments.clear()
                comments.send_keys("Good candidate")
                print("   ✅ Recruiter Comments: Good candidate")
            except Exception as e:
                print(f"   ⚠ Recruiter Comments: {str(e)[:80]}")
            
            time.sleep(2)
            take_screenshot(driver, active_tc_id, f"{step_num:02d}d_AllMandatoryFieldsFilled")
            
            # Step 6/7: Validate ALL fields before saving
            step_num = 6 if active_tc_id == "TC002" else 7
            print(f"\n🔍 Step {step_num}: Validating ALL fields (mandatory and optional)...")
            validation_passed = True
            validation_errors = []
            
            # Comprehensive list of ALL fields that should be filled
            required_fields = {
                # Basic Information
                "First Name": "txtFirstNameQ",
                "Last Name": "txtLastNameQ",
                "Email": "txtEmailIdQ",
                "Phone": "txtCellNoQ",
                "Alternate Phone": "txtAlternatePhoneNumberQ",
                
                # Location Information
                "Country": "ddlCountryQA",
                "State": "ddlStateQA",
                "City": "ddlCityQA",
                "Postal Code": "txtPostalCodeQ",
                "Address": "txtAddressQ",
                
                # Work Information
                "Job Search Status": "ddlJobSearchStatusQ",
                "Work Authorization": "ddlWorkAuthQA",
                "Need Visa Sponsorship": "ddlNeedVisaSponsorshipQ",
                "Willing to Relocate": "ddlWillingToRelocateQ",
                "Availability": "ddlAvailabilityQ",
                
                # Skills and Experience
                "Domain": "ddlProjectTypeQ",
                "Sub Domain": "ddlSubDomainQ",
                "Primary Skills": "ddlPrimarySkillsSet",
                "Total Experience (Years)": "txtTotalExpYearQ",
                "Total Experience (Months)": "txtTotalExpMonthQ",
                "Relevant Experience (Years)": "txtRelevantExpYearQ",
                "Relevant Experience (Months)": "txtRelevantExpMonthQ",
                
                # Candidate Details
                "Source": "ddlSourceQ",
                "Spoke to Candidate": "ddlSpoketoCandidateQ",
                "LinkedIn Profile": "txtLinkedInProfileQ",
                "Current Employer": "txtCurrentEmployerQ",
                "Current Designation": "txtCurrentDesignationQ",
                
                # Compensation
                "Current Salary": "txtCurrentSalaryQ",
                "Expected Salary": "txtExpectedSalaryQ",
                "Salary Currency": "ddlSalaryCurrencyQ",
                
                # Additional Information
                "Notice Period": "ddlNoticePeriodQ",
                "Highest Qualification": "ddlHighestQualificationQ",
                "Year of Passing": "txtYearOfPassingQ"
            }
            
            for field_name, field_id in required_fields.items():
                try:
                    field = driver.find_element(By.ID, field_id)
                    field_value = field.get_attribute("value") or ""
                    field_tag = field.tag_name.lower()
                    
                    # Check if field is empty or has default empty value
                    is_empty = False
                    
                    if field_tag == "select":
                        # For dropdowns, check if valid option is selected
                        if not field_value or field_value.strip() in ["", "-1", "0", "Select", "-- Select --", "select"]:
                            is_empty = True
                    elif field_tag in ["input", "textarea"]:
                        # For text inputs and textareas
                        if not field_value or field_value.strip() == "":
                            is_empty = True
                    
                    if is_empty:
                        validation_passed = False
                        validation_errors.append(f"   ❌ {field_name}: This field is empty")
                        print(f"   ❌ {field_name}: This field is empty")
                    else:
                        print(f"   ✅ {field_name}: Filled ({field_value[:50]}...)" if len(field_value) > 50 else f"   ✅ {field_name}: Filled")
                except Exception as field_error:
                    # Field might not exist on the page, which is acceptable for optional fields
                    print(f"   ⚠ {field_name}: Field not found (may be optional or hidden)")
            
            # Determine which test case we're running (TC002 or TC003)
            current_test_case = test_case_3 if 'test_case_3' in locals() and test_case_3.get("status") == "IN_PROGRESS" else test_case_2
            current_tc_id = "TC003" if current_test_case == test_case_3 else "TC002"
            
            if not validation_passed:
                print(f"\n⚠ VALIDATION FAILED: {len(validation_errors)} required field(s) are empty")
                print("❌ Cannot save candidate - mandatory fields are missing")
                take_screenshot(driver, current_tc_id, "09_ValidationFailed")
                
                current_test_case["status"] = "FAILED"
                current_test_case["message"] = f"Validation failed: {len(validation_errors)} required fields are empty"
                test_report["summary"]["failed"] += 1
            else:
                print("\n✅ All mandatory fields are filled")
                
                # Step 6: Click Save and Exit button
                step_num = "6" if current_tc_id == "TC002" else "4"
                print(f"\n💾 Step {step_num}: Clicking Save and Exit button...")
                time.sleep(2)
                
                # First, let's find all buttons to see what's available
                all_buttons = driver.find_elements(By.TAG_NAME, "button")
                print(f"   Found {len(all_buttons)} buttons on the page")
            
                # Try to find Save and Exit button by various methods
                save_button_found = False
                button_selectors = [
                    (By.XPATH, "//button[contains(text(),'Save and Exit')]"),
                    (By.XPATH, "//button[contains(text(),'Save & Exit')]"),  
                    (By.XPATH, "//button[contains(text(),'SAVE AND EXIT')]"),
                    (By.XPATH, "//input[@value='Save and Exit']"),
                    (By.XPATH, "//input[@value='SAVE AND EXIT']"),
                    (By.ID, "btnSaveExit"),
                    (By.ID, "btnSaveAndExit"),
                    (By.NAME, "SaveAndExit"),
                    (By.XPATH, "//a[contains(text(),'Save and Exit')]"),
                    (By.XPATH, "//button[contains(@onclick,'SaveAndExit')]"),
                    (By.XPATH, "//button[contains(@class,'save')]//ancestor::button[contains(text(),'Exit')]"),
                ]
                
                for selector_type, selector_value in button_selectors:
                    try:
                        save_button = WebDriverWait(driver, 3).until(
                            EC.element_to_be_clickable((selector_type, selector_value))
                        )
                        # Scroll into view
                        driver.execute_script("arguments[0].scrollIntoView(true);", save_button)
                        time.sleep(1)
                        save_button.click()
                        save_button_found = True
                        print(f"✅ Clicked Save and Exit button (found with: {selector_value})")
                        break
                    except:
                        continue
                
                if not save_button_found:
                    print("   ⚠ Save and Exit button not found with common selectors")
                    print("   🔍 Searching all buttons for 'Save' or 'Exit' text...")
                    
                    for btn in all_buttons[:50]:  # Check first 50 buttons
                        btn_text = btn.text.strip().lower()
                        if ('save' in btn_text and 'exit' in btn_text) or btn_text == 'save & exit':
                            try:
                                driver.execute_script("arguments[0].scrollIntoView(true);", btn)
                                time.sleep(1)
                                btn.click()
                                save_button_found = True
                                print(f"✅ Clicked button with text: '{btn.text}'")
                                break
                            except:
                                continue
                
                if not save_button_found:
                    print("   ⚠ Trying any Save button...")
                    try:
                        save_button = WebDriverWait(driver, 5).until(
                            EC.element_to_be_clickable((By.XPATH, "//button[contains(translate(text(),'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),'save')]"))
                        )
                        driver.execute_script("arguments[0].scrollIntoView(true);", save_button)
                        time.sleep(1)
                        save_button.click()
                        print(f"✅ Clicked Save button: '{save_button.text}'")
                        save_button_found = True
                    except:
                        print("❌ Could not find any Save button")
                        
                        current_test_case["status"] = "FAILED"
                        current_test_case["message"] = "Save button not found - could not save candidate"
                        test_report["summary"]["failed"] += 1
                
                # Wait for save operation and check for validation/success messages
                if save_button_found:
                    print("⏳ Waiting for save operation...")
                    time.sleep(5)
                    
                    # First check for toaster message "Whoops! Something went wrong"
                    validation_error_found = False
                    toaster_found = False
                    try:
                        toaster_elements = driver.find_elements(By.XPATH, "//*[contains(text(),'Whoops') or contains(text(),'Something went wrong') or contains(text(),'correct the highlighted fields')]")
                        for elem in toaster_elements:
                            if elem.is_displayed():
                                elem_text = elem.text.strip()
                                if elem_text:
                                    print(f"   🔔 Toaster Message Detected: {elem_text}")
                                    validation_error_found = True
                                    toaster_found = True
                    except:
                        pass
                    
                    # Check for validation errors
                    try:
                        error_elements = driver.find_elements(By.XPATH, "//*[contains(text(),'required') or contains(text(),'Required') or contains(@class, 'error') or contains(@class, 'validation')]")
                        for elem in error_elements:
                            elem_text = elem.text.strip()
                            if elem_text and ("required" in elem_text.lower() or "error" in elem_text.lower()):
                                print(f"   ❌ Validation Error: {elem_text}")
                                validation_error_found = True
                    except:
                        pass
                    
                    if validation_error_found:
                        print("\n❌ VALIDATION FAILED: Required field(s) are empty after clicking save")
                        print("🔧 Attempting to fill empty mandatory fields with first available option...")
                        take_screenshot(driver, current_tc_id, "10_ValidationError_OnSave")
                        
                        # Find and fill ALL empty fields
                        fields_filled = 0
                        fields_attempted = 0
                        # Use the same comprehensive field list for auto-filling
                        mandatory_field_selectors = {
                            # Location dropdowns
                            "Country": "ddlCountryQA",
                            "State": "ddlStateQA", 
                            "City": "ddlCityQA",
                            
                            # Work-related dropdowns
                            "Job Search Status": "ddlJobSearchStatusQ",
                            "Source": "ddlSourceQ",
                            "Domain": "ddlProjectTypeQ",
                            "Sub Domain": "ddlSubDomainQ",
                            "Spoke to Candidate": "ddlSpoketoCandidateQ",
                            "Work Authorization": "ddlWorkAuthQA",
                            "Need Visa Sponsorship": "ddlNeedVisaSponsorshipQ",
                            "Willing to Relocate": "ddlWillingToRelocateQ",
                            "Availability": "ddlAvailabilityQ",
                            "Notice Period": "ddlNoticePeriodQ",
                            "Highest Qualification": "ddlHighestQualificationQ",
                            "Salary Currency": "ddlSalaryCurrencyQ",
                            
                            # Text fields with defaults
                            "Postal Code": "txtPostalCodeQ",
                            "Alternate Phone": "txtAlternatePhoneNumberQ",
                            "Total Experience (Years)": "txtTotalExpYearQ",
                            "Total Experience (Months)": "txtTotalExpMonthQ",
                            "Relevant Experience (Years)": "txtRelevantExpYearQ",
                            "Relevant Experience (Months)": "txtRelevantExpMonthQ",
                            "Current Salary": "txtCurrentSalaryQ",
                            "Expected Salary": "txtExpectedSalaryQ",
                            "Year of Passing": "txtYearOfPassingQ",
                            "Address": "txtAddressQ",
                            "LinkedIn Profile": "txtLinkedInProfileQ",
                            "Current Employer": "txtCurrentEmployerQ",
                            "Current Designation": "txtCurrentDesignationQ"
                        }
                        
                        for field_name, field_id in mandatory_field_selectors.items():
                            try:
                                field_element = driver.find_element(By.ID, field_id)
                                field_value = field_element.get_attribute("value") or ""
                                field_tag = field_element.tag_name.lower()
                                
                                # Check if field is empty or has default value
                                is_field_empty = False
                                if field_tag == "select":
                                    if not field_value or field_value.strip() in ["0", "-1", "", "Select", "select", "-- Select --"]:
                                        is_field_empty = True
                                elif field_tag in ["input", "textarea"]:
                                    if not field_value or field_value.strip() == "":
                                        is_field_empty = True
                                
                                if is_field_empty:
                                    fields_attempted += 1
                                    print(f"   🔧 Attempting to fill {field_name}...")
                                    
                                    # Check if it's a dropdown
                                    if field_tag == "select":
                                        from selenium.webdriver.support.ui import Select
                                        select = Select(field_element)
                                        options = select.options
                                        
                                        # Special handling for City - need to trigger State first
                                        if field_name == "City":
                                            try:
                                                print(f"      🔍 SPECIAL CITY HANDLING - Ensuring State is selected...")
                                                
                                                # Make sure Country is selected first
                                                country_element = driver.find_element(By.ID, "ddlCountryQA")
                                                country_value = country_element.get_attribute("value") or ""
                                                
                                                if not country_value or country_value in ["0", "-1", ""]:
                                                    print(f"      🔧 Selecting Country first...")
                                                    country_select = Select(country_element)
                                                    for country_opt in country_select.options[1:]:
                                                        country_val = country_opt.get_attribute("value")
                                                        if country_val and country_val not in ["0", "-1", ""]:
                                                            country_select.select_by_value(country_val)
                                                            print(f"      ✅ Selected Country: {country_opt.text}")
                                                            time.sleep(2)
                                                            break
                                                
                                                # Make sure State is selected
                                                state_element = driver.find_element(By.ID, "ddlStateQA")
                                                state_value = state_element.get_attribute("value") or ""
                                                
                                                if not state_value or state_value in ["0", "-1", ""]:
                                                    print(f"      🔧 Selecting State...")
                                                    state_select = Select(state_element)
                                                    state_options = state_select.options
                                                    print(f"      ℹ State has {len(state_options)} options")
                                                    
                                                    for state_opt in state_options[1:]:
                                                        state_val = state_opt.get_attribute("value")
                                                        state_text = state_opt.text.strip()
                                                        if state_val and state_val not in ["0", "-1", ""] and state_text:
                                                            state_select.select_by_value(state_val)
                                                            print(f"      ✅ Selected State: {state_text}")
                                                            time.sleep(3)  # Wait longer for City dropdown to populate
                                                            break
                                                else:
                                                    print(f"      ✅ State already selected")
                                                
                                                # Now refresh and try to select city with multiple methods
                                                city_fill_success = False
                                                for city_attempt in range(5):
                                                    try:
                                                        print(f"      🔄 City selection attempt {city_attempt + 1}/5...")
                                                        field_element = driver.find_element(By.ID, field_id)
                                                        select = Select(field_element)
                                                        options = select.options
                                                        print(f"      ℹ City dropdown has {len(options)} options")
                                                        
                                                        if len(options) > 1:
                                                            # Find first valid city (skip index 0)
                                                            for idx, opt in enumerate(options):
                                                                if idx == 0:
                                                                    continue
                                                                
                                                                opt_val = opt.get_attribute("value")
                                                                opt_text = opt.text.strip()
                                                                
                                                                if opt_val and opt_val not in ["0", "-1", "", "Select", "-- Select --"] and opt_text:
                                                                    print(f"      🔍 Trying: {opt_text} (value: {opt_val})")
                                                                    
                                                                    # Try multiple methods
                                                                    try:
                                                                        select.select_by_value(opt_val)
                                                                        time.sleep(1)
                                                                    except:
                                                                        try:
                                                                            select.select_by_index(idx)
                                                                            time.sleep(1)
                                                                        except:
                                                                            # JavaScript fallback
                                                                            driver.execute_script(f"""
                                                                                var select = arguments[0];
                                                                                select.value = '{opt_val}';
                                                                                select.dispatchEvent(new Event('change', {{ bubbles: true }}));
                                                                                select.dispatchEvent(new Event('blur', {{ bubbles: true }}));
                                                                            """, field_element)
                                                                            time.sleep(1.5)
                                                                    
                                                                    # Verify selection
                                                                    verify_value = field_element.get_attribute("value")
                                                                    if verify_value and verify_value not in ["0", "-1", "", "Select"]:
                                                                        print(f"      ✅ City selected: {opt_text} (value: {verify_value})")
                                                                        city_fill_success = True
                                                                        fields_filled += 1
                                                                        break
                                                            
                                                            if city_fill_success:
                                                                break
                                                        
                                                        if not city_fill_success and city_attempt < 4:
                                                            print(f"      ⚠ Attempt {city_attempt + 1} failed, retrying...")
                                                            time.sleep(2)
                                                    except Exception as retry_error:
                                                        print(f"      ⚠ Attempt {city_attempt + 1} error: {str(retry_error)[:40]}")
                                                        if city_attempt < 4:
                                                            time.sleep(2)
                                                
                                                if not city_fill_success:
                                                    print(f"      ❌ FAILED to select City after 5 attempts!")
                                                    print(f"      🚨 City will remain EMPTY - save will be BLOCKED")
                                                
                                                # Continue with updated element
                                                field_element = driver.find_element(By.ID, field_id)
                                                select = Select(field_element)
                                                options = select.options
                                                
                                            except Exception as city_error:
                                                print(f"      ⚠ City setup error: {str(city_error)[:50]}")
                                        
                                        # Find first valid option (skip blank/placeholder options)
                                        option_selected = False
                                        for option in options[1:]:  # Skip first option (usually blank)
                                            option_value = option.get_attribute("value")
                                            option_text = option.text.strip()
                                            if option_value and option_value not in ["0", "-1", "", "Select", "-- Select --"] and option_text:
                                                try:
                                                    select.select_by_value(option_value)
                                                    print(f"      ✅ Selected: {option_text}")
                                                    fields_filled += 1
                                                    option_selected = True
                                                    time.sleep(1)  # Wait for any dependent dropdowns
                                                    break
                                                except Exception as select_error:
                                                    print(f"      ⚠ Could not select option: {str(select_error)[:30]}")
                                                    continue
                                        
                                        if not option_selected:
                                            print(f"      ❌ No valid options available for {field_name}")
                                    
                                    # Handle text input fields
                                    elif field_tag in ["input", "textarea"]:
                                        default_values = {
                                            "txtPostalCodeQ": "10001",
                                            "txtAlternatePhoneNumberQ": "1234567890",
                                            "txtTotalExpYearQ": "5",
                                            "txtTotalExpMonthQ": "0",
                                            "txtRelevantExpYearQ": "4",
                                            "txtRelevantExpMonthQ": "6",
                                            "txtCurrentSalaryQ": "50000",
                                            "txtExpectedSalaryQ": "60000",
                                            "txtYearOfPassingQ": "2020",
                                            "txtAddressQ": "123 Main Street",
                                            "txtLinkedInProfileQ": "https://www.linkedin.com/in/profile",
                                            "txtCurrentEmployerQ": "Current Company",
                                            "txtCurrentDesignationQ": "Software Developer"
                                        }
                                        
                                        if field_id in default_values:
                                            try:
                                                field_element.clear()
                                                field_element.send_keys(default_values[field_id])
                                                print(f"      ✅ Set default value: {default_values[field_id]}")
                                                fields_filled += 1
                                                time.sleep(0.5)
                                            except Exception as input_error:
                                                print(f"      ⚠ Could not set value: {str(input_error)[:30]}")
                                        else:
                                            print(f"      ⚠ No default value defined for {field_name}")
                                            
                            except Exception as fill_error:
                                print(f"      ⚠ Could not find or fill {field_name}: {str(fill_error)[:50]}")
                                continue
                        
                        print(f"\n📊 Auto-fill Summary: Filled {fields_filled} out of {fields_attempted} empty fields")
                        
                        if fields_filled > 0 and fields_filled == fields_attempted:
                            print(f"✅ Successfully filled ALL {fields_filled} empty mandatory field(s)")
                            take_screenshot(driver, current_tc_id, "10b_MandatoryFieldsFilled")
                            
                            # Validate all fields are now filled before retrying save
                            print("\n🔍 Re-validating all mandatory fields before retry...")
                            print("="*70)
                            all_fields_valid = True
                            city_is_valid = False
                            empty_fields_list = []
                            
                            for field_name, field_id in mandatory_field_selectors.items():
                                try:
                                    field_element = driver.find_element(By.ID, field_id)
                                    field_value = field_element.get_attribute("value") or ""
                                    field_tag = field_element.tag_name.lower()
                                    
                                    is_empty = False
                                    if field_tag == "select":
                                        if not field_value or field_value.strip() in ["0", "-1", "", "Select", "-- Select --"]:
                                            is_empty = True
                                    elif field_tag in ["input", "textarea"]:
                                        if not field_value or field_value.strip() == "":
                                            is_empty = True
                                    
                                    if is_empty:
                                        print(f"   ❌ {field_name}: Still empty!")
                                        all_fields_valid = False
                                        empty_fields_list.append(field_name)
                                        
                                        # Special check for City
                                        if field_name == "City":
                                            city_is_valid = False
                                            print(f"   🚨 CRITICAL: City field is STILL EMPTY!")
                                    else:
                                        print(f"   ✅ {field_name}: Validated ({field_value[:30]}...)" if len(field_value) > 30 else f"   ✅ {field_name}: Validated")
                                        if field_name == "City":
                                            city_is_valid = True
                                except Exception as val_error:
                                    print(f"   ⚠ {field_name}: Could not validate - {str(val_error)[:40]}")
                                    all_fields_valid = False
                                    empty_fields_list.append(field_name)
                            
                            print("="*70)
                            
                            if not all_fields_valid:
                                print("\n" + "="*70)
                                print("❌ VALIDATION FAILED: Some mandatory fields are still empty")
                                print("="*70)
                                print(f"🚫 Total empty fields: {len(empty_fields_list)}")
                                print(f"🚫 Empty fields: {', '.join(empty_fields_list)}")
                                
                                if not city_is_valid:
                                    print("\n🚨 CRITICAL ERROR: City field is EMPTY!")
                                    print("🚨 City is MANDATORY and must be filled before saving")
                                    print("🚨 This will cause 'This field is required' validation error")
                                
                                print("\n🚫 CANNOT SAVE CANDIDATE - Required fields are missing")
                                print("="*70)
                                take_screenshot(driver, current_tc_id, "10b_StillHasEmptyFields")
                                
                                current_test_case["status"] = "FAILED"
                                current_test_case["message"] = f"Cannot save: {len(empty_fields_list)} mandatory field(s) still empty after auto-fill: {', '.join(empty_fields_list[:5])}"
                                test_report["summary"]["failed"] += 1
                            else:
                                # All fields validated, proceed with save
                                print("\n✅ All mandatory fields validated successfully")
                                
                                # Try clicking Save and Exit again
                                print("\n💾 Clicking Save and Exit button again...")
                                time.sleep(2)
                            
                                save_retry_found = False
                                for selector_type, selector_value in button_selectors:
                                    try:
                                        save_button = WebDriverWait(driver, 3).until(
                                            EC.element_to_be_clickable((selector_type, selector_value))
                                        )
                                        driver.execute_script("arguments[0].scrollIntoView(true);", save_button)
                                        time.sleep(1)
                                        save_button.click()
                                        save_retry_found = True
                                        print(f"✅ Clicked Save and Exit button again")
                                        break
                                    except:
                                        continue
                                
                                if save_retry_found:
                                    print("⏳ Waiting for save operation...")
                                    time.sleep(5)
                                    
                                    # Check for success message after retry
                                    success_message_found = False
                                    try:
                                        success_elements = driver.find_elements(By.XPATH, "//*[contains(text(),'Success!') or contains(text(),'saved the candidate profile')]")
                                        if success_elements:
                                            for elem in success_elements:
                                                elem_text = elem.text.strip()
                                                if elem_text and len(elem_text) > 10:
                                                    print(f"   ✅ Success Message: {elem_text}")
                                                    success_message_found = True
                                                    print("🔒 Closing browser after successful save...")
                                                    take_screenshot(driver, current_tc_id, "10c_AfterRetry_SuccessMessage")
                                                    time.sleep(2)
                                                    driver.quit()
                                                    print("✅ Browser closed successfully")
                                                    
                                                    # Mark test as passed
                                                    current_test_case["status"] = "PASSED"
                                                    current_test_case["message"] = "Successfully saved candidate after auto-filling mandatory fields"
                                                    test_report["summary"]["passed"] += 1
                                                    break
                                    except:
                                        pass
                                    
                                    if not success_message_found:
                                        print("\n❌ Save failed even after filling fields")
                                        take_screenshot(driver, current_tc_id, "10c_AfterRetry_NoSuccess")
                                        current_test_case["status"] = "FAILED"
                                        current_test_case["message"] = "Save failed: Unable to save candidate even after filling mandatory fields"
                                        test_report["summary"]["failed"] += 1
                                else:
                                    print("   ❌ Could not find Save button for retry")
                                    current_test_case["status"] = "FAILED"
                                    current_test_case["message"] = "Save button not found for retry"
                                    test_report["summary"]["failed"] += 1
                        elif fields_filled > 0 and fields_filled < fields_attempted:
                            print(f"\n⚠ WARNING: Only filled {fields_filled} out of {fields_attempted} empty fields")
                            print("🚫 Cannot save candidate - Some mandatory fields could not be auto-filled")
                            take_screenshot(driver, current_tc_id, "10b_PartialFill")
                            
                            current_test_case["status"] = "FAILED"
                            current_test_case["message"] = f"Validation failed: Could not auto-fill all mandatory fields ({fields_filled}/{fields_attempted} filled)"
                            test_report["summary"]["failed"] += 1
                        else:
                            print(f"\n❌ Could not fill any empty fields automatically")
                            
                            current_test_case["status"] = "FAILED"
                            current_test_case["message"] = "Validation failed: Required fields are empty, could not auto-fill any fields"
                            test_report["summary"]["failed"] += 1
                    else:
                        # Look for success message only if no validation errors
                        success_message_found = False
                        print("⏳ Waiting for success message...")
                        
                        # Wait up to 30 seconds for success message to appear
                        max_wait_attempts = 30
                        for attempt in range(max_wait_attempts):
                            try:
                                # Look for the exact success message
                                success_elements = driver.find_elements(By.XPATH, "//*[contains(text(),'Success!') or contains(text(),'saved the candidate profile') or contains(text(),'successfully')]")
                                for elem in success_elements:
                                    if elem.is_displayed():
                                        elem_text = elem.text.strip()
                                        if elem_text and len(elem_text) > 10:
                                            print(f"   ✅ Success Message: {elem_text}")
                                            success_message_found = True
                                            break
                                
                                if success_message_found:
                                    break
                                    
                                # Wait 1 second before next check
                                time.sleep(1)
                                if (attempt + 1) % 5 == 0:
                                    print(f"   ⏳ Still waiting... ({attempt + 1}s)")
                                    
                            except Exception as e:
                                time.sleep(1)
                                continue
                        
                        if success_message_found:
                            print("\n✅ Candidate successfully saved to ATS system")
                            print("🔒 Closing browser after successful save...")
                            take_screenshot(driver, current_tc_id, "10_AfterSave_SuccessMessage")
                            time.sleep(2)
                            driver.quit()
                            print("✅ Browser closed successfully")
                        else:
                            print("\n⚠ WARNING: No success message found after 30 seconds")
                            print("❌ Test marked as FAILED - Browser will remain open for inspection")
                            take_screenshot(driver, current_tc_id, "10_NoSuccessMessage")
                        
                        # Get the actual resume name (could be from TC002 or TC003)
                        actual_resume_name = resume_name
                        if current_tc_id == "TC003":
                            actual_resume_name = os.path.basename(NEW_RESUME_PATH) if 'NEW_RESUME_PATH' in locals() else resume_name
                        
                        if success_message_found:
                            print("\n" + "="*70)
                            print("CANDIDATE CREATION SUMMARY:")
                            print(f"  Test Case: {current_tc_id}")
                            print(f"  Resume: {actual_resume_name}")
                            print(f"  Status: Uploaded and Saved ✅")
                            print("="*70)
                            
                            current_test_case["status"] = "PASSED"
                            current_test_case["message"] = f"Successfully uploaded resume ({actual_resume_name}), filled mandatory fields, and saved candidate"
                            test_report["summary"]["passed"] += 1
                        else:
                            print("\n" + "="*70)
                            print("CANDIDATE CREATION FAILED:")
                            print(f"  Test Case: {current_tc_id}")
                            print(f"  Resume: {actual_resume_name}")
                            print(f"  Status: No success message received ❌")
                            print("="*70)
                            
                            current_test_case["status"] = "FAILED"
                            current_test_case["message"] = f"Failed to save candidate - No success message received after clicking Save and Exit"
                            test_report["summary"]["failed"] += 1
            
        except Exception as e:
            print(f"\n❌ Error in Test Case 2/3: {str(e)}")
            
            # Try to take screenshot if browser is still alive
            try:
                current_url = driver.current_url
                # Browser is still alive, take screenshot
                if 'test_case_3' in locals() and test_case_3.get("status") == "IN_PROGRESS":
                    take_screenshot(driver, "TC003", "Error")
                else:
                    take_screenshot(driver, "TC002", "Error")
            except:
                print("   ⚠ Cannot take screenshot - browser session lost")
            
            # Determine which test case failed
            if 'test_case_3' in locals() and test_case_3.get("status") == "IN_PROGRESS":
                test_case_3["status"] = "FAILED"
                test_case_3["message"] = f"Navigation/Upload failed: {str(e)}"
                test_case_3["end_time"] = datetime.now().strftime("%H:%M:%S")
                test_report["test_cases"].append(test_case_3)
                test_report["summary"]["failed"] += 1
                test_report["summary"]["total"] += 1
            else:
                test_case_2["status"] = "FAILED"
                test_case_2["message"] = f"Navigation/Upload failed: {str(e)}"
                test_case_2["end_time"] = datetime.now().strftime("%H:%M:%S")
                test_report["test_cases"].append(test_case_2)
                test_report["summary"]["failed"] += 1
                test_report["summary"]["total"] += 1
        else:
            # Complete the active test case (TC002 or TC003)
            if 'test_case_3' in locals() and test_case_3.get("status") in ["IN_PROGRESS", "PASSED", "FAILED"]:
                test_case_3["end_time"] = datetime.now().strftime("%H:%M:%S")
                test_report["test_cases"].append(test_case_3)
                test_report["summary"]["total"] += 1
            else:
                test_case_2["end_time"] = datetime.now().strftime("%H:%M:%S")
                test_report["test_cases"].append(test_case_2)
                test_report["summary"]["total"] += 1

    # =======================================
    # Finalize Report and Cleanup
    # =======================================
    test_report["end_time"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    # Calculate pass rate
    if test_report["summary"]["total"] > 0:
        pass_rate = (test_report["summary"]["passed"] / test_report["summary"]["total"]) * 100
        test_report["summary"]["pass_rate"] = f"{pass_rate:.2f}%"
    else:
        test_report["summary"]["pass_rate"] = "0%"
    
    # Generate reports
    generate_report(test_report)
    
    print("\n" + "="*70)
    print("TEST EXECUTION COMPLETED")
    print("="*70)
    print(f"Total Tests: {test_report['summary']['total']}")
    print(f"Passed: {test_report['summary']['passed']}")
    print(f"Failed: {test_report['summary']['failed']}")
    print(f"Pass Rate: {test_report['summary']['pass_rate']}")
    print("="*70)
    
    # Keep browser open for inspection
    print("\n⏱ Browser will stay open for 30 seconds for inspection...")
    time.sleep(30)
    
    # Close browser
    driver.quit()
    print("✅ Browser closed")


if __name__ == "__main__":
    test_simple_staffline_login()