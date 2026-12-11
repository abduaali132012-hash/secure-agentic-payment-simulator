# Newman API Test Report

## Project

**Secure Agentic Payment Simulator**

![Secure Agentic Payment Simulator Swagger UI](../docs/screenshots/swagger-ui.png)

## Overview

This directory contains the HTML test report generated using **Newman**, the command-line runner for Postman.

The report documents automated API testing for the Secure Agentic Payment Simulator FastAPI service, including health checks, payment creation, payment retrieval, policy evaluation, immutable payment record protection, and soft deletion.

## Test Execution Summary

| Metric | Result |
| :--- | ---: |
| Total Requests | 9 |
| Total Assertions | 45 |
| Passed Assertions | 45 |
| Failed Tests | 0 |
| Skipped Tests | 0 |
| Prerequest Scripts | 10 |
| Test Scripts | 17 |
| Total Run Duration | 998 ms |
| Average Response Time | 19 ms |

## Tools and Technologies

- **Python and FastAPI** — REST API backend
- **SQLite** — Payment data storage
- **Postman** — API test collection and local environment
- **Newman** — Command-line collection runner
- **Newman HTML Extra Reporter** — HTML test report generation

## Report File

- `newman-report.html` — Open this file in a web browser to view the detailed test execution summary, request and response information, and assertion results.

## How to Generate the Report

### 1. Start the FastAPI server

From the project root directory, run:

```powershell
uvicorn app.main:app --reload
```

Keep this terminal running.

### 2. Open another PowerShell terminal

Navigate to the project root directory and activate the virtual environment if necessary.

### 3. Run the Newman collection

Execute:

```powershell
newman run ".\postman\Secure Agentic Payment Simulator API Tests.postman_collection.json" -e ".\postman\Secure Agentic Payment Simulator - Local.postman_environment.json" -r cli -r htmlextra --reporter-htmlextra-export ".\reports\newman-report.html"
```

### 4. View the HTML report

Open `reports/newman-report.html` in your web browser.

## Important Notes

- The FastAPI server must be running before executing the Newman collection.
- The Postman collection and local environment files must be available in the `postman` directory.
- The HTML report is generated in the `reports` directory.
- Test results reflect the execution documented in this report and may change when the collection is run again.

## Project Purpose

This project demonstrates API development, payment policy validation, database operations, automated API testing, and test report generation.

**Disclaimer:** This is an educational payment simulation. It does not process real financial transactions.