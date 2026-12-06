# ExotiVeg – Software Testing and Automation Testing Project

## Project Overview

**ExotiVeg – Online E-Commerce Platform for Exotic and Premium Vegetables**

This repository documents the software testing activities performed on the ExotiVeg e-commerce web application.

The project focuses on understanding the Software Testing Life Cycle (STLC), preparing test documentation, performing manual testing, validating application functionality through API testing, and learning automation testing.

The testing project is carried out in stages, beginning with understanding the application and identifying test scenarios, followed by test case preparation, execution, defect reporting, and automation testing.

The primary objective is to gain practical experience in software testing using real application functionality.

---

## Project Information

| Attribute | Details |
|---|---|
| Project Name | ExotiVeg – Software Testing and Automation Testing |
| Application Under Test | ExotiVeg E-Commerce Web Application |
| Project Type | Manual Testing, API Testing, Automation Testing |
| Testing Environment | Localhost |
| Application URL | http://localhost/ExotiVeg/ |
| API Testing Tool | Postman |
| Automation Framework | Selenium WebDriver with Pytest (Learning) |
| Performance Testing Tool | Apache JMeter (Learning) |
| Database | MySQL |
| Development Environment | XAMPP |
| Programming Language | Python |
| Version Control | Git |
| Repository Hosting | GitHub |

---

## Testing Objectives

- Understand the functionality of the ExotiVeg web application.
- Identify application features and define testing scope.
- Prepare test scenarios and test cases.
- Execute manual test cases and document results.
- Perform functional and negative testing.
- Validate application endpoints using Postman.
- Identify and document defects.
- Understand the Software Testing Life Cycle.
- Learn web automation testing using Selenium and Pytest.
- Maintain organized testing documentation in GitHub.

---

# Project Testing Stages

## Stage 1 – Application Understanding and Testing Scope

### Objective

Understand the ExotiVeg application and identify the features that require testing.

### Activities

- Explore the application.
- Understand customer and administrator functionalities.
- Identify important application workflows.
- Identify areas where invalid inputs may cause errors.
- Define the testing scope.

### Application Modules Identified

**Customer Module**
- Registration
- Login
- Product browsing
- Shopping cart
- Profile management
- Order placement
- Order cancellation
- Order history

**Administrator Module**
- Admin login
- Product management
- Category management
- Order management
- User management
- Inventory management
- Customer message management

### Outcome

A basic understanding of the application and its functional modules was established to support test planning and test case preparation.

---

## Stage 2 – Test Planning and Test Documentation

### Objective

Prepare testing documentation before executing test cases.

### Activities

- Define testing objectives and scope.
- Identify testing types.
- Prepare test scenarios.
- Prepare detailed test cases.
- Define expected results.
- Establish a method for recording actual results and execution status.

### Testing Documents

| Document | Description |
|---|---|
| Test Plan | Defines testing scope, objectives, approach, and activities. |
| Test Scenarios | Identifies application functionalities and workflows to be tested. |
| Test Cases | Contains test steps, test data, expected results, and execution status. |
| Test Execution Results | Records actual results and pass/fail status. |
| Defect Report | Documents defects identified during testing. |
| Test Summary Report | Summarizes testing activities and results. |

These documents provide a structured approach to testing the ExotiVeg application.

---

## Stage 3 – Manual Testing

### Objective

Verify that the application's functionalities work according to the expected requirements.

### Testing Activities

- Execute test cases manually.
- Validate application behavior.
- Verify positive and negative scenarios.
- Check input validation.
- Compare actual results with expected results.
- Record test execution results.

### Testing Types

| Testing Type | Description |
|---|---|
| Functional Testing | Verifies that application features work correctly. |
| Negative Testing | Verifies application behavior with invalid inputs. |
| Smoke Testing | Checks whether important application functionalities are working. |
| Regression Testing | Verifies that existing functionality continues to work after changes. |
| Manual Testing | Executes test cases manually without automation scripts. |

### Areas Covered

- Registration form validation.
- Login functionality.
- Product page functionality.
- Password validation.
- Duplicate account validation.
- Application response validation.

### Outcome

Manual testing provided an understanding of application behavior and helped identify scenarios for further API testing.

---

## Stage 4 – API Testing Using Postman

### Objective

Test the application's HTTP endpoints and validate server responses using Postman.

### Tools Used

- Postman
- XAMPP
- Apache
- MySQL

### API Testing Activities

- Configure HTTP requests.
- Test application endpoints.
- Verify HTTP response status codes.
- Validate response messages.
- Test valid and invalid inputs.
- Verify registration and login behavior.
- Test negative scenarios.
- Record actual results.

### API Endpoint Tested

| Endpoint | Method | Purpose |
|---|---|---|
| `/ExotiVeg/products.php` | GET | Verify product endpoint accessibility and response. |

The endpoint was tested using the local XAMPP environment.

### Registration Testing

The following registration scenarios were tested:

| Test Scenario | Expected Behavior |
|---|---|
| Submit valid registration details | Registration should be processed successfully. |
| Register using an existing email | Application should display an appropriate validation message. |
| Submit mismatched passwords | Application should display a password mismatch message. |

### Login Testing

Login functionality was tested using valid credentials.

The application response and login behavior were verified.

Additional negative login scenarios can be included in future test execution.

### Postman Test Execution

During API testing, the following behaviors were observed:

| Scenario | Observed Result |
|---|---|
| Access product endpoint | HTTP 200 response |
| Valid registration | Successful registration response |
| Duplicate email registration | Existing account validation message |
| Password mismatch | Password mismatch validation message |
| Valid login | Successful login behavior |
| Invalid credentials | Login redirection or validation behavior |

**Note:** HTTP 200 does not always mean an operation succeeded. The response body and actual application behavior must also be verified.

### Outcome

Hands-on experience was gained in configuring requests, testing endpoints, validating responses, and identifying application behavior through Postman.

---

## Stage 5 – Postman Collection and GitHub Documentation

### Objective

Organize API testing requests and maintain testing work in GitHub.

### Activities

- Create and organize Postman requests.
- Configure request methods and URLs.
- Test application endpoints.
- Verify responses.
- Save the Postman collection.
- Document the testing work.
- Upload the testing artifacts to GitHub.

### Deliverables

- Postman Collection
- Test Plan
- Test Scenarios
- Test Cases and Execution Results
- Defect Report, if defects are identified
- Test Summary Report

The Postman collection allows the API requests to be reused and executed again.

---

## Stage 6 – Automation Testing

### Objective

Begin learning automation testing and understand how repetitive test cases can be executed automatically.

### Technologies

- Python
- Selenium WebDriver
- Pytest

### Learning Activities

- Understand automation testing fundamentals.
- Learn Selenium WebDriver.
- Understand browser automation.
- Learn Pytest test functions.
- Execute basic automated tests.
- Understand the difference between manual and automated testing.

### Automation Testing Scope

The initial automation testing scope includes:

- Login functionality.
- Registration functionality.
- Form validation.
- Basic web application navigation.
- Repeated functional test execution.

**Current Status:** Learning and initial practice.

Automation scripts and execution results will be documented as they are developed.

---

## Stage 7 – Performance Testing

### Objective

Learn how to evaluate application performance under different testing conditions.

### Tool

Apache JMeter

### Planned Activities

- Understand performance testing fundamentals.
- Configure HTTP requests.
- Create basic test plans.
- Learn thread groups and virtual users.
- Execute basic load tests.
- Analyze response times and throughput.

**Current Status:** Learning and exploration.

Performance testing results will be documented after actual test execution.

---

# Test Environment

## Application Environment

The ExotiVeg application is executed locally using XAMPP.

### Environment Requirements

| Component | Requirement |
|---|---|
| Operating System | Windows |
| Web Server | Apache |
| Database Server | MySQL |
| Local Environment | XAMPP |
| Browser | Chrome or another supported browser |
| API Testing | Postman |
| Automation | Python, Selenium, Pytest |

### Application URL

```text
http://localhost/ExotiVeg/
```

### Example API Endpoint

```text
http://localhost/ExotiVeg/products.php
```

---

# Testing Workflow

The testing project follows this general workflow:

1. Understand the application.
2. Identify application modules.
3. Define testing scope.
4. Prepare the test plan.
5. Create test scenarios.
6. Prepare test cases.
7. Execute manual testing.
8. Perform API testing using Postman.
9. Record actual results.
10. Report identified defects.
11. Prepare the test summary report.
12. Learn and implement automation testing.
13. Explore performance testing.

This workflow will be updated as additional testing activities are completed.

---

# Project Structure

The testing repository is intended to maintain testing documentation, API testing resources, and automation scripts.

```text
ExotiVeg-Automation-Testing/
│
├── README.md
│
├── Test-Plan/
│   └── Test_Plan.pdf
│
├── Test-Scenarios/
│   └── Test_Scenarios.xlsx
│
├── Test-Cases/
│   └── Test_Cases_and_Execution_Results.xlsx
│
├── API-Testing/
│   └── ExotiVeg_Postman_Collection.json
│
├── Defect-Reports/
│   └── Defect_Report.xlsx
│
├── Test-Reports/
│   └── Test_Summary_Report.pdf
│
└── Automation-Testing/
    └── Selenium-Pytest/
```

**Note:** This is a suggested organization. The actual repository structure may differ. Only files that have been created and uploaded should be listed as completed deliverables.

---

# Skills Demonstrated

### Manual Testing
- Test Planning
- Test Scenario Preparation
- Test Case Design
- Test Case Execution
- Functional Testing
- Negative Testing
- Regression Testing Fundamentals
- Defect Reporting

### API Testing
- Postman
- HTTP Request Methods
- HTTP Status Code Validation
- Response Validation
- Positive and Negative API Testing

### Automation Testing
- Python
- Selenium WebDriver
- Pytest
- Basic Browser Automation

### Performance Testing
- Apache JMeter
- Performance Testing Fundamentals

### Other Tools
- Git
- GitHub
- XAMPP
- MySQL

---

# Learning Outcomes

Through this project, I am developing practical knowledge of:

- Software Testing Life Cycle (STLC).
- Software Development Life Cycle (SDLC).
- Manual testing processes.
- Test case preparation and execution.
- API testing using Postman.
- HTTP request and response validation.
- Defect identification and documentation.
- Automation testing fundamentals.
- Selenium WebDriver and Pytest.
- Performance testing fundamentals.
- Git and GitHub for maintaining testing documentation.

---

# Future Enhancements

The project will be expanded with the following activities:

- Complete functional testing of all application modules.
- Expand the test case repository.
- Execute additional negative test scenarios.
- Document and track identified defects.
- Develop Selenium automation scripts.
- Implement Pytest-based test execution.
- Explore API automation.
- Execute performance tests using JMeter.
- Maintain updated test execution reports.
- Improve test coverage.

---

# Author

**Pranav Chougule**

MCA Student | Aspiring Software Tester

### GitHub

[ExotiVeg Automation Testing Repository](https://github.com/chpranav101/ExotiVeg-Automation-Testing)

[GitHub Profile](https://github.com/chpranav101)

---

## Disclaimer

This is an educational software testing project developed to gain practical experience in manual testing, API testing, and automation testing.

The testing scope and project documentation will evolve as additional testing activities are completed.
