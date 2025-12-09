# Candidate Automation Project

Automation framework for candidate management and resume processing.

## Project Structure

- `Add new candidate.py` - Main script for adding new candidates
- `create_resume_template.py` - Resume template creation
- `inspect_*.py` - Various inspection scripts for form fields and UI elements
- `candidate_framework/` - Test automation framework
- `Jenkinsfile` - CI/CD pipeline configuration

## Setup

1. Install dependencies:
```bash
pip install -r candidate_framework/requirements.txt
```

2. Run tests:
```bash
cd candidate_framework
pytest
```

## Jenkins Integration

See `jenkins-setup-instructions.md` for CI/CD setup details.
