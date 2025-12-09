# Jenkins Setup Instructions for Add New Candidate Automation

## Prerequisites

1. **Jenkins Installation**
   - Download Jenkins from: https://www.jenkins.io/download/
   - Install Jenkins on your Windows machine
   - Access Jenkins at: http://localhost:8080

2. **Required Jenkins Plugins**
   - Pipeline Plugin (usually pre-installed)
   - Git Plugin (if using version control)
   - HTML Publisher Plugin (for HTML reports)

## Setup Steps

### 1. Configure Jenkins

1. Open Jenkins: http://localhost:8080
2. Navigate to **Manage Jenkins** → **Manage Plugins**
3. Install required plugins:
   - Pipeline
   - HTML Publisher Plugin
   - Timestamper (optional, for better logs)

### 2. Create New Pipeline Job

1. Click **New Item**
2. Enter name: `Add-New-Candidate-Daily-QA`
3. Select **Pipeline**
4. Click **OK**

### 3. Configure Pipeline

1. **General Settings:**
   - Description: `Daily automation to add new candidates in QA environment (Mon-Fri at 9 AM IST)`
   - ✓ Check "Discard old builds"
   - Days to keep builds: 30
   - Max # of builds to keep: 20

2. **Build Triggers:**
   - The Jenkinsfile already has the cron schedule configured
   - Schedule: `30 3 * * 1-5` (9 AM IST = 3:30 AM UTC, Monday-Friday)
   - Alternatively, you can add it here too:
     ```
     H 3 * * 1-5
     ```

3. **Pipeline Configuration:**
   - Definition: **Pipeline script from SCM** (if using Git)
     - OR -
   - Definition: **Pipeline script** (paste Jenkinsfile content directly)
   
   **Option A: Using File System**
   - Select: **Pipeline script**
   - Paste the entire Jenkinsfile content
   
   **Option B: Using Git Repository** (Recommended)
   - Select: **Pipeline script from SCM**
   - SCM: Git
   - Repository URL: Your Git repository URL
   - Script Path: `Jenkinsfile`

4. Click **Save**

### 4. Verify Paths in Jenkinsfile

Update these paths in the Jenkinsfile if needed:

```groovy
environment {
    PYTHON_PATH = 'C:\\Users\\13407\\AppData\\Local\\Programs\\Python\\Python313\\python.exe'
    SCRIPT_PATH = 'C:\\Users\\13407\\Add new candidate.py'
    QA_URL = 'https://staffline-qa.compunnel.com/Login/Login'
}
```

### 5. Test the Pipeline

1. Click **Build Now** to run manually first
2. Check **Console Output** for any errors
3. Verify all stages pass:
   - ✓ Setup
   - ✓ Install Dependencies
   - ✓ Run Add New Candidate Script
   - ✓ Archive Reports

### 6. Schedule Details

**Cron Expression:** `30 3 * * 1-5`

- `30` = 30th minute
- `3` = 3rd hour (UTC)
- `*` = every day of month
- `*` = every month
- `1-5` = Monday to Friday

**IST to UTC Conversion:**
- 9:00 AM IST = 3:30 AM UTC
- Jenkins uses UTC time by default

**Execution Schedule:**
- Monday: 9:00 AM IST
- Tuesday: 9:00 AM IST
- Wednesday: 9:00 AM IST
- Thursday: 9:00 AM IST
- Friday: 9:00 AM IST
- Saturday & Sunday: No execution

## Monitoring and Reports

### View Build History
- Click on the job name
- View **Build History** panel on left
- Click on build number to see details

### Check Reports
- Go to build → **Artifacts**
- Download:
  - HTML reports (`test_reports/*.html`)
  - JSON reports (`test_reports/*.json`)
  - Screenshots (`*.png`)

### View Console Output
- Click on build number
- Click **Console Output**
- See real-time execution logs

## Email Notifications (Optional)

To receive email notifications on build failure:

1. **Configure Email in Jenkins:**
   - Manage Jenkins → Configure System
   - Find "Extended E-mail Notification"
   - Add SMTP server details

2. **Add to Jenkinsfile:**
   ```groovy
   post {
       failure {
           emailext (
               subject: "FAILED: Add New Candidate - ${env.BUILD_NUMBER}",
               body: "Build failed. Check: ${env.BUILD_URL}",
               to: 'your-email@example.com'
           )
       }
   }
   ```

## Troubleshooting

### Build Fails with Python Not Found
- Update `PYTHON_PATH` in Jenkinsfile
- Verify Python installation: `python --version`

### Script Execution Fails
- Check Console Output for detailed error
- Verify script path exists
- Check file permissions

### Reports Not Archived
- Verify `test_reports` folder exists
- Check reports are generated after script execution
- Ensure paths in Jenkinsfile match actual report locations

### Time Zone Issues
- Jenkins uses UTC by default
- Verify cron expression converts IST to UTC correctly
- Test with manual build first

## Manual Execution

To run the job manually:
1. Go to job page
2. Click **Build Now**
3. Monitor in **Console Output**

## Disable Scheduled Runs

To temporarily disable:
1. Go to job configuration
2. Uncheck the cron trigger
3. Save

## Best Practices

1. **Test Manually First:** Always run a manual build before relying on scheduled execution
2. **Monitor Initial Runs:** Check first few scheduled runs to ensure timing is correct
3. **Keep Logs:** Archive old build logs for troubleshooting
4. **Update Credentials:** Store credentials securely using Jenkins Credentials Plugin
5. **Version Control:** Store Jenkinsfile in Git for change tracking

## Next Steps

After setup:
1. ✓ Run manual test build
2. ✓ Wait for first scheduled run (next weekday 9 AM IST)
3. ✓ Verify execution and reports
4. ✓ Set up email notifications (optional)
5. ✓ Configure backup strategy for reports

## Support

For issues:
- Check Jenkins logs: `C:\Users\{username}\.jenkins\jobs\{job-name}\builds\`
- View Console Output in Jenkins UI
- Review script logs in `test_reports` folder
