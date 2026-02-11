# QA Automation Framework (Python)

[![Python](https://img.shields.io/badge/Python-3.11-blue)](https://www.python.org/)
[![PyTest](https://img.shields.io/badge/PyTest-Testing-orange)](https://docs.pytest.org/)
[![Selenium](https://img.shields.io/badge/Selenium-Automation-green)](https://www.selenium.dev/)

## 📌 Overview

This repository contains a modular QA automation framework built with Python, PyTest, and Selenium.

It demonstrates:
- Page Object Model (POM) structure
- Reusable test utilities
- Clean separation between tests and framework code
- Configurable test execution
## 🛠 Tech Stack

- Python  
- Selenium WebDriver  
- PyTest  
- webdriver-manager  

## 🚀 How to Run

1️⃣ Install dependencies:
```bash
pip install -r requirements.txt
2️⃣ Run all tests:
pytest -v
🧠 What is tested

Login functionality

Functionality on different pages

Test assertions using POM

📌 Page Object Model (POM)

This framework uses the Page Object Model to:

separate UI logic from test logic

improve readability and maintenance

reuse common functionality

Example:
from framework.pages.login_page import LoginPage

def test_login(browser):
    login = LoginPage(browser)
    login.open()
    login.login("standard_user", "secret_password")
📸 Demo (optional screenshot)

Add a screenshot of the test result here if desired:
![Test Run Demo](assets/run-screenshot.png)
💡 Notes

You can integrate this framework with Jenkins or GitHub Actions

You can extend it with API testing or reporting integration
