pipeline {
    agent any
    
    // Schedule: 9 AM IST (3:30 AM UTC) Monday to Friday
    // IST is UTC+5:30, so 9:00 AM IST = 3:30 AM UTC
    triggers {
        cron('30 3 * * 1-5')
    }
    
    environment {
        PYTHON_PATH = 'C:\\Users\\13407\\AppData\\Local\\Programs\\Python\\Python313\\python.exe'
        SCRIPT_PATH = 'C:\\Users\\13407\\Add new candidate.py'
        QA_URL = 'https://staffline-qa.compunnel.com/Login/Login'
    }
    
    stages {
        stage('Setup') {
            steps {
                echo 'Setting up environment...'
                echo "Current time: ${new Date()}"
                echo "Environment: QA"
                
                // Verify Python installation
                bat """
                    echo Python Version:
                    "${PYTHON_PATH}" --version
                """
                
                // Verify script exists
                bat """
                    if exist "${SCRIPT_PATH}" (
                        echo Script found: ${SCRIPT_PATH}
                    ) else (
                        echo ERROR: Script not found!
                        exit /b 1
                    )
                """
            }
        }
        
        stage('Install Dependencies') {
            steps {
                echo 'Installing/Updating Python dependencies...'
                bat """
                    "${PYTHON_PATH}" -m pip install --upgrade pip
                    "${PYTHON_PATH}" -m pip install selenium webdriver-manager
                """
            }
        }
        
        stage('Run Add New Candidate Script') {
            steps {
                echo 'Running Add New Candidate automation script...'
                echo "Target URL: ${QA_URL}"
                
                script {
                    try {
                        bat """
                            cd C:\\Users\\13407
                            "${PYTHON_PATH}" "Add new candidate.py"
                        """
                        echo 'Script execution completed successfully'
                    } catch (Exception e) {
                        echo "Script execution failed: ${e.message}"
                        currentBuild.result = 'FAILURE'
                        error("Script execution failed")
                    }
                }
            }
        }
        
        stage('Archive Reports') {
            steps {
                echo 'Archiving test reports...'
                
                script {
                    try {
                        // Archive HTML reports
                        archiveArtifacts artifacts: 'test_reports/*.html', allowEmptyArchive: true
                        
                        // Archive JSON reports
                        archiveArtifacts artifacts: 'test_reports/*.json', allowEmptyArchive: true
                        
                        // Archive text reports
                        archiveArtifacts artifacts: 'test_reports/*.txt', allowEmptyArchive: true
                        
                        // Archive screenshots
                        archiveArtifacts artifacts: '*.png', allowEmptyArchive: true
                        
                        echo 'Reports archived successfully'
                    } catch (Exception e) {
                        echo "Warning: Could not archive some artifacts: ${e.message}"
                    }
                }
            }
        }
    }
    
    post {
        always {
            echo 'Cleaning up...'
            // Clean workspace after execution
            cleanWs(deleteDirs: true, disableDeferredWipeout: true, 
                    notFailBuild: true, 
                    patterns: [[pattern: '*.png', type: 'EXCLUDE'],
                               [pattern: 'test_reports/**', type: 'EXCLUDE']])
            
            // Send email report
            script {
                try {
                    def reportAttachments = ''
                    def reportFiles = findFiles(glob: 'test_reports/*.html')
                    
                    emailext (
                        to: 'vandana.yadav@compunnel.com',
                        subject: "Add New Candidate Automation Report - ${currentBuild.currentResult} - ${env.BUILD_NUMBER}",
                        body: """
                            <html>
                            <body>
                                <h2>Add New Candidate Automation Test Report</h2>
                                <p><strong>Build Number:</strong> ${env.BUILD_NUMBER}</p>
                                <p><strong>Build Status:</strong> ${currentBuild.currentResult}</p>
                                <p><strong>Build URL:</strong> <a href="${env.BUILD_URL}">${env.BUILD_URL}</a></p>
                                <p><strong>Execution Time:</strong> ${new Date()}</p>
                                <p><strong>Schedule:</strong> Monday-Friday at 9:00 AM IST</p>
                                <hr>
                                <p>Please find the detailed test reports in the attachments.</p>
                                <p>Screenshots and JSON reports are also archived in Jenkins: <a href="${env.BUILD_URL}artifact/">View Artifacts</a></p>
                            </body>
                            </html>
                        """,
                        mimeType: 'text/html',
                        attachmentsPattern: 'test_reports/*.html, test_reports/*.json, test_reports/*.txt',
                        attachLog: true
                    )
                    echo 'Email report sent to vandana.yadav@compunnel.com'
                } catch (Exception e) {
                    echo "Warning: Could not send email: ${e.message}"
                    echo "Please ensure Jenkins Email Extension plugin is installed and SMTP is configured"
                }
            }
        }
        
        success {
            echo 'Pipeline completed successfully!'
            echo 'All test cases executed and reports generated'
        }
        
        failure {
            echo 'Pipeline failed!'
            echo 'Check logs for error details'
        }
        
        unstable {
            echo 'Pipeline completed with warnings'
        }
    }
}
