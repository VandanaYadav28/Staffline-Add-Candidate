# Quick Start Guide

## 🚀 Getting Started in 5 Minutes

### Step 1: Navigate to Framework Directory
```powershell
cd C:\Users\13407\candidate_framework
```

### Step 2: Update Configuration
Edit `config\config.json` and update your credentials:
```json
{
  "credentials": {
    "username": "YOUR_USERNAME",
    "password": "YOUR_PASSWORD"
  }
}
```

### Step 3: Run Tests
```powershell
.\run_tests.ps1
```

That's it! The script will:
- Create virtual environment (if needed)
- Install dependencies
- Run all tests
- Generate HTML report in `test_reports/`

## 📋 Manual Setup (Alternative)

### Install Dependencies
```powershell
pip install -r requirements.txt
```

### Run Specific Test
```powershell
# Test duplicate resume detection
pytest tests/ui_tests/test_add_candidate.py::TestAddCandidate::test_duplicate_resume_detection -v

# Test add new candidate
pytest tests/ui_tests/test_add_candidate.py::TestAddCandidate::test_add_new_candidate -v

# Run all tests with HTML report
pytest tests/ui_tests/ -v --html=test_reports/report.html --self-contained-html
```

## 📂 Important Files to Configure

1. **config/config.json** - Update credentials and resume paths
2. **resumes** - Place your test resume files at configured paths

## 📊 View Reports

After test execution, open:
```
test_reports/Candidate_Test_Report_[timestamp].html
```

## 🔍 Understanding Test Results

- ✅ **PASSED** - Test completed successfully
- ❌ **FAILED** - Test failed (check screenshot in report)
- **Screenshots** - Automatically captured on failure
- **Browser Info** - Included in report

## 📖 Next Steps

1. Review `README.md` for detailed documentation
2. Review `FRAMEWORK_COMPARISON.md` to understand framework structure
3. Add more test cases in `tests/ui_tests/`
4. Create new page objects in `pages/` as needed

## 🛠️ Troubleshooting

### Issue: Module import errors
**Solution**: Make sure you're in the framework root directory when running tests

### Issue: Chrome driver not found
**Solution**: The framework uses webdriver-manager which automatically downloads drivers

### Issue: Test fails with timeout
**Solution**: Increase `wait_timeout` in config.json (default: 60 seconds)

### Issue: City not selected
**Solution**: The framework has 5 retry attempts with JavaScript fallbacks - check logs for details

## 📧 Support

For issues or questions, check:
1. Test execution logs in console
2. Screenshots in test_reports/screenshots/
3. HTML report for detailed failure information
