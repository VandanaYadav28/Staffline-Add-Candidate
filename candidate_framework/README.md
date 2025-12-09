# Candidate Management Test Automation Framework

This is a Page Object Model (POM) based test automation framework for Staffline Candidate Management System.

## Framework Structure

```
candidate_framework/
├── config/
│   └── config.json              # Configuration file
├── pages/
│   ├── base/
│   │   ├── base_page.py         # Base page class
│   │   └── base_page_props.py   # Base page properties
│   ├── login_page/
│   │   ├── login_page.py        # Login page methods
│   │   └── login_page_props.py  # Login page locators
│   ├── add_candidate_page/
│   │   ├── add_candidate_page.py      # Add candidate page methods
│   │   └── add_candidate_page_props.py # Add candidate page locators
│   └── manage_candidate_page/   # Manage candidate page (future)
├── tests/
│   ├── ui_tests/
│   │   └── test_add_candidate.py # Add candidate test cases
│   ├── base_test.py             # Base test class
│   └── base_ui_test.py          # Base UI test class
├── utils/
│   ├── config_loader.py         # Load configuration
│   ├── wait.py                  # Wait utilities
│   └── ui_utils.py              # UI utility functions
├── test_reports/                # Test execution reports
├── conftest.py                  # Pytest fixtures and hooks
├── requirements.txt             # Python dependencies
└── README.md                    # This file
```

## Setup Instructions

### 1. Install Python Dependencies
```bash
pip install -r requirements.txt
```

### 2. Configure Test Data
Edit `config/config.json` and update:
- `credentials.username` - Your Staffline username
- `credentials.password` - Your Staffline password
- `resumes.existing_resume_path` - Path to existing resume (for duplicate detection test)
- `resumes.new_resume_path` - Path to new resume to upload

### 3. Run Tests

Run all tests:
```bash
pytest tests/ui_tests/test_add_candidate.py -v --html=test_reports/report.html
```

Run specific test:
```bash
pytest tests/ui_tests/test_add_candidate.py::TestAddCandidate::test_duplicate_resume_detection -v
```

Run in headless mode:
```bash
# Edit config.json and set "run_headless": "y"
pytest tests/ui_tests/ -v
```

## Test Cases

### TC001: Duplicate Resume Detection
- **Purpose**: Verify system detects and prevents duplicate candidate entry
- **Steps**:
  1. Login to Staffline
  2. Navigate to Add Candidate page
  3. Upload existing resume
  4. Verify duplicate detection message appears
- **Expected**: System shows "duplicate profile" message and marks test as PASSED

### TC002: Add New Candidate
- **Purpose**: Successfully add a new candidate with complete information
- **Steps**:
  1. Login to Staffline
  2. Navigate to Add Candidate page
  3. Upload new resume
  4. Fill location fields (Country → State → City cascade)
  5. Fill all mandatory fields
  6. Click Save and Exit
  7. Verify success message
- **Expected**: Candidate is saved successfully, success message appears

## Design Pattern

### Page Object Model (POM)
- **Separation of Concerns**: Locators in `*_props.py`, methods in `*_page.py`
- **Reusability**: Page objects can be reused across multiple tests
- **Maintainability**: Changes to UI only require updates in one place

### Test Structure
- **Base Classes**: Common functionality in `BasePage` and `BaseUITest`
- **Test Classes**: Inherit from `BaseUITest`, use page objects
- **Fixtures**: Setup/teardown in `conftest.py`

## Configuration

### config.json Options
```json
{
  "host": "https://staffline.compunnel.com/Account/Login",
  "browser_name": "chrome",
  "run_headless": "n",
  "credentials": {
    "username": "your_username",
    "password": "your_password"
  },
  "resumes": {
    "existing_resume_path": "path/to/existing/resume.pdf",
    "new_resume_path": "path/to/new/resume.docx"
  },
  "wait_timeout": 60
}
```

## Reports

Test reports are generated in `test_reports/` directory:
- HTML reports with screenshots on failure
- Timestamped filenames
- Browser and URL information included

## Features

- ✅ Page Object Model (POM) design pattern
- ✅ Configurable via JSON
- ✅ Automatic screenshot on failure
- ✅ HTML test reports with pytest-html
- ✅ Explicit waits with custom Wait class
- ✅ Support for Microsoft SSO login
- ✅ Robust city selection with multiple retry attempts
- ✅ Proper cascade handling for Country → State → City
- ✅ Duplicate resume detection
- ✅ Field validation and error handling

## Future Enhancements

- [ ] Add Manage Candidate page objects
- [ ] Add more test cases (edit, delete, search)
- [ ] Add API test support
- [ ] Add parallel execution support
- [ ] Add CI/CD integration
- [ ] Add test data management
- [ ] Add logging framework
