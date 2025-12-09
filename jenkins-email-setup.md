# Jenkins Email Configuration for Test Reports

## Overview
The Jenkinsfile is now configured to automatically send test reports to **vandana.yadav@compunnel.com** after each scheduled run (Monday-Friday at 9:00 AM IST).

## Email Details

### Recipients
- **To:** vandana.yadav@compunnel.com

### Email Contents
- **Subject:** Add New Candidate Automation Report - [STATUS] - [BUILD_NUMBER]
- **Body:** HTML formatted with:
  - Build number and status
  - Build URL for detailed logs
  - Execution timestamp
  - Schedule information
  - Links to view artifacts

### Attachments
- HTML test reports (`test_reports/*.html`)
- JSON reports (`test_reports/*.json`)
- Text reports (`test_reports/*.txt`)
- Build console log

## Prerequisites

### 1. Install Email Extension Plugin
In Jenkins, go to:
```
Manage Jenkins → Manage Plugins → Available
Search for: "Email Extension Plugin"
Install and restart Jenkins
```

### 2. Configure SMTP Settings
Go to: `Manage Jenkins → Configure System → Extended E-mail Notification`

#### For Gmail SMTP (Example):
```
SMTP Server: smtp.gmail.com
SMTP Port: 587
Credentials: Add → Username/Password
  - Username: your-email@gmail.com
  - Password: App-specific password (not regular password)
Use SSL: Unchecked
Use TLS: Checked
```

#### For Compunnel/Corporate SMTP:
```
SMTP Server: [Your company SMTP server]
SMTP Port: 25 or 587 or 465
Credentials: Add corporate email credentials
SSL/TLS: As required by your IT department
```

**Contact your IT department for:**
- SMTP server address
- Port number
- Authentication requirements
- SSL/TLS settings

### 3. Test Email Configuration
1. Go to `Manage Jenkins → Configure System`
2. Scroll to `Extended E-mail Notification`
3. Click `Test configuration by sending test e-mail`
4. Enter: vandana.yadav@compunnel.com
5. Click `Test configuration`

If successful, you should receive a test email.

### 4. Configure Default Email Settings
In `Manage Jenkins → Configure System → E-mail Notification`:
```
SMTP server: [Same as above]
Default user e-mail suffix: @compunnel.com
Use SMTP Authentication: Yes
User Name: [Your email]
Password: [Your password]
Use SSL: As required
SMTP Port: [Same as above]
```

Click `Test configuration by sending test e-mail` here as well.

## What Gets Sent

### On Success:
- Email with status: SUCCESS
- HTML report showing all passed test cases
- JSON report with detailed test data
- Screenshots archived (accessible via Jenkins)

### On Failure:
- Email with status: FAILURE
- HTML report showing failed test case details
- Error screenshots attached
- Console log for debugging

### Email Frequency:
- **Scheduled Runs:** Monday-Friday at 9:00 AM IST
- **Manual Runs:** Whenever you click "Build Now"

## Troubleshooting

### Email Not Received

1. **Check Jenkins Console Output:**
   ```
   Look for: "Email report sent to vandana.yadav@compunnel.com"
   Or error: "Warning: Could not send email: [error message]"
   ```

2. **Verify SMTP Settings:**
   - Correct SMTP server and port
   - Valid credentials
   - Firewall/network allows SMTP traffic

3. **Check Spam/Junk Folder:**
   - Jenkins emails might be filtered
   - Add Jenkins email to safe senders

4. **Test Email Extension Plugin:**
   ```groovy
   // Simple test in Jenkins Pipeline Syntax
   emailext to: 'vandana.yadav@compunnel.com',
            subject: 'Test Email',
            body: 'This is a test'
   ```

### Gmail App Password Setup (If Using Gmail)

If using Gmail SMTP, you need an **App Password** (not your regular password):

1. Go to Google Account Settings
2. Security → 2-Step Verification (enable if not enabled)
3. Security → App passwords
4. Generate new app password for "Mail"
5. Use this 16-character password in Jenkins credentials

### Corporate Email Issues

If using Compunnel email:
- Contact IT support for SMTP settings
- Some corporate servers require VPN connection
- May need to whitelist Jenkins server IP
- Internal mail servers might have different ports

## Customization

### Add More Recipients
Edit Jenkinsfile line:
```groovy
to: 'vandana.yadav@compunnel.com',
```

Change to:
```groovy
to: 'vandana.yadav@compunnel.com, person2@compunnel.com, person3@compunnel.com',
```

### Change Email Subject
Edit the subject line:
```groovy
subject: "Add New Candidate Automation Report - ${currentBuild.currentResult} - ${env.BUILD_NUMBER}",
```

### Modify Email Body
Edit the body HTML section in Jenkinsfile to customize content.

### Send Only on Failure
Move the emailext block from `post { always }` to `post { failure }`.

## Verification Steps

After setting up:

1. ✅ Install Email Extension Plugin
2. ✅ Configure SMTP settings
3. ✅ Test configuration with test email
4. ✅ Run a manual Jenkins build
5. ✅ Check vandana.yadav@compunnel.com inbox
6. ✅ Verify attachments are included
7. ✅ Wait for scheduled run (9 AM IST Mon-Fri)

## Support

If you encounter issues:
1. Check Jenkins build console output for email errors
2. Verify SMTP settings with IT department
3. Test with a personal email first (Gmail) to isolate issues
4. Check Jenkins system logs: `Manage Jenkins → System Log`

## Example Email Preview

```
Subject: Add New Candidate Automation Report - SUCCESS - 42

Body:
┌─────────────────────────────────────────────────┐
│ Add New Candidate Automation Test Report       │
├─────────────────────────────────────────────────┤
│ Build Number: 42                                │
│ Build Status: SUCCESS                           │
│ Build URL: http://your-jenkins/job/name/42     │
│ Execution Time: Mon Dec 09 09:05:23 IST 2025   │
│ Schedule: Monday-Friday at 9:00 AM IST         │
├─────────────────────────────────────────────────┤
│ Please find the detailed test reports in the   │
│ attachments.                                    │
│                                                 │
│ Screenshots and JSON reports are also archived  │
│ in Jenkins: View Artifacts                     │
└─────────────────────────────────────────────────┘

Attachments:
📎 test_report_20251209090523.html
📎 test_report_20251209090523.json
📎 test_summary_20251209090523.txt
📎 build_log.txt
```
