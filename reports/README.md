# Newman API Test Report

## Project
**Secure Agentic Payment Simulator**

## Overview
This directory contains the HTML test report generated using **Newman**, the command-line runner for Postman. It documents automated end-to-end API testing for the **Secure Agentic Payment Simulator** FastAPI service.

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
| Total Run Duration | 875 ms |
| Average Response Time | 9 ms |

## Tools and Technologies
- **Python** & **FastAPI** (API backend)
- **SQLite** (persistence layer)
- **Postman** (collection & environment definitions)
- **Newman** (CLI collection execution)
- **Newman HTML Extra Reporter** (`htmlextra` dashboard output)

## Report File
- `newman-report.html` — Open this file in a web browser to inspect the interactive test execution summary, request details, and assertions.

## How to Generate the Report
Start the FastAPI application locally (defaulting to `http://127.0.0.1:8000`), then run from the project root in PowerShell:

```powershell
newman run ".\postman\Secure Agentic Payment Simulator API Tests.postman_collection.json" -e ".\postman\Secure Agentic Payment Simulator - Local.postman_environment.json" -r htmlextra --reporter-htmlextra-export ".\reports\newman-report.html"