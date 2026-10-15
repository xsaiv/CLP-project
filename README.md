# CLP-project
# AI-Based Phishing & Scam Detection System

A secure web-based phishing and scam detection system that analyzes URLs using machine learning, rule-based detection, and threat intelligence.

The project also includes security controls such as a firewall, web application firewall, authentication, rate limiting, logging, and controlled penetration testing using Kali Linux.

## Project Objectives

- Detect phishing and scam URLs
- Analyze URLs using machine learning
- Apply rule-based phishing checks
- Integrate threat intelligence using PhishTank
- Generate a risk score for submitted URLs
- Classify URLs by risk level
- Store scan results and security events
- Provide a security dashboard
- Secure the web application against common attacks
- Perform controlled penetration testing in an isolated environment

## System Architecture

The planned system flow is:

User  
↓  
Web Frontend  
↓  
Nginx + ModSecurity WAF  
↓  
FastAPI Backend  
↓  
URL Feature Extraction  
↓  
Machine Learning + Rule-Based Detection + Threat Intelligence  
↓  
Risk Scoring Engine  
↓  
Allow / Warn / Block  
↓  
Database + Security Logging + Dashboard

## Machine Learning

The machine learning component uses URL-based features extracted from the PhiUSIIL Phishing URL Dataset.

Three models were tested:

- Logistic Regression
- Random Forest
- Gradient Boosting

The models were evaluated using:

- Accuracy
- Precision
- Recall
- F1-score
- ROC-AUC
- Confusion Matrix
- False Positive analysis
- False Negative analysis

Logistic Regression was selected as the current final machine learning model because it achieved the strongest overall balance across the evaluation metrics.

## Selected URL Features

The current ML model uses 19 URL-based features:

- URLLength
- DomainLength
- IsDomainIP
- TLD
- TLDLength
- NoOfSubDomain
- HasObfuscation
- NoOfObfuscatedChar
- ObfuscationRatio
- NoOfLettersInURL
- LetterRatioInURL
- NoOfDegitsInURL
- DegitRatioInURL
- NoOfEqualsInURL
- NoOfQMarkInURL
- NoOfAmpersandInURL
- NoOfOtherSpecialCharsInURL
- SpacialCharRatioInURL
- IsHTTPS

## Technologies

### Frontend
- HTML
- CSS
- JavaScript

### Backend
- Python
- FastAPI

### Machine Learning
- scikit-learn
- pandas
- Google Colab

### Database
- SQLite

### Security
- UFW Firewall
- Nginx
- ModSecurity
- OWASP Core Rule Set
- Authentication
- Authorization
- Input Validation
- Rate Limiting
- Security Logging

### Threat Intelligence
- PhishTank

### Infrastructure and Testing
- Ubuntu Server
- Kali Linux
- VirtualBox

### Development
- Visual Studio Code
- Git
- GitHub

## Virtual Lab

The project uses two VirtualBox virtual machines:

### Ubuntu Server
Hosts the phishing detection system and security controls.

### Kali Linux
Used for controlled penetration testing and security validation.

The two virtual machines communicate through an isolated host-only network.

## Security Testing

The system will be tested against common web application attacks such as:

- SQL Injection
- Cross-Site Scripting (XSS)
- Brute-force attempts
- Unauthorized access
- Excessive requests
- Malformed requests

The objective is to demonstrate:

Attack → Detection → Prevention → Logging → Evidence

## Risk Scoring

The final system will combine:

- Machine learning prediction
- Rule-based URL analysis
- Threat intelligence results

These signals will be combined to generate a final risk score and risk classification.

Example risk levels:

- Low
- Medium
- High
- Critical

## Dashboard

The planned dashboard will display information such as:

- Total URLs scanned
- Phishing detections
- Legitimate URLs
- Risk scores
- PhishTank matches
- Targeted companies or brands
- Recent scans
- Security events
- Blocked requests

# AI-Based Phishing and Scam Detection System

## Backend

The backend is implemented using FastAPI and currently supports URL
analysis using:

- 17-feature machine-learning model
- Rule-based URL analysis
- PhishTank threat intelligence
- Risk scoring
- Risk-level classification
- Recommended security actions

## Run the backend

Activate the virtual environment:

```bash
source venv/bin/activate

## Current Progress

### Week 1
- Project title finalized
- Ubuntu and Kali VMs created
- Virtual network configured
- Kali and Ubuntu communication tested
- Development environment installed
- Dataset researched
- Git repository created
- Project documentation started

### Week 2
- Dataset cleaned
- 19 URL features selected
- Group-aware train/test split created
- Logistic Regression trained
- Random Forest trained
- Gradient Boosting trained
- Model evaluation completed
- Random Forest threshold tuning tested
- Feature importance analyzed
- Logistic Regression selected as current final ML model
- ML pipeline prepared for saving and integration

## Project Status

Currently under development as a senior ICT project.
