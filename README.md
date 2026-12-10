# Secure Agentic Payment Simulator

A beginner-friendly Python project that simulates secure payment processing with merchant authorization, transaction limits, human approval, and API testing.

## Project Overview

The Secure Agentic Payment Simulator demonstrates how payment rules and security checks can be implemented in a Python application.

It provides a command-line simulator and a REST API built with FastAPI. Payment records are stored in a local SQLite database.

**Important:** This is an educational simulation. It does not process real payments or connect to banks or payment providers.

## Features

- Merchant authorization checks
- Maximum transaction limit
- Daily spending limit
- Human approval for transactions above a configured threshold
- Payment creation and retrieval
- Protection against modifying existing payment records
- Soft deletion of payment records
- SQLite database integration
- Automated tests with pytest
- API testing with Postman and Newman
- HTML test report generation

## Technology Stack

- Python
- FastAPI
- SQLite
- pytest
- Postman
- Newman
- Newman HTML Extra Reporter

## Payment Rules

| Rule | Configuration |
| --- | --- |
| Maximum transaction amount | $500 |
| Daily spending limit | $1,000 |
| Human approval threshold | Above $300 |
| Authorized merchants | Amazon, Dell, Microsoft |

These are simulation rules configured in the project, not real payment-provider policies.

## API Endpoints

| Method | Endpoint | Purpose |
| --- | --- | --- |
| GET | `/` | API root |
| GET | `/health` | Health check |
| POST | `/payments` | Create a payment |
| GET | `/payments` | Retrieve payment records |
| GET | `/payments/{payment_id}` | Retrieve one payment |
| PUT | `/payments/{payment_id}` | Protected update operation |
| DELETE | `/payments/{payment_id}` | Soft-delete a payment |

## Run the Project Locally

### 1. Clone the repository

```powershell
git clone https://github.com/abduaali132012-hash/secure-agentic-payment-simulator.git
cd secure-agentic-payment-simulator
```

Replace `https://github.com/abduaali132012-hash/secure-agentic-payment-simulator.git` with the actual repository URL.

### 2. Create a virtual environment

```powershell
python -m venv .venv
```

### 3. Activate the virtual environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```powershell
pip install fastapi uvicorn pytest httpx
```

### 5. Start the API

```powershell
uvicorn app.main:app --reload
```

### 6. Open the API documentation

Visit [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs).

## Run Automated Tests

```powershell
python -m pytest -v
```

## Postman and Newman Testing

The `postman/` folder contains the exported Postman collection and local environment.

Run the collection using Newman:

```powershell
newman run ".\postman\Secure Agentic Payment Simulator API Tests.postman_collection.json" -e ".\postman\Secure Agentic Payment Simulator - Local.postman_environment.json"
```

Generate the HTML report:

```powershell
newman run ".\postman\Secure Agentic Payment Simulator API Tests.postman_collection.json" -e ".\postman\Secure Agentic Payment Simulator - Local.postman_environment.json" -r htmlextra --reporter-htmlextra-export ".\reports\newman-report.html"
```

The generated report is stored in `reports/newman-report.html`.

## Project Structure

```text
secure-agentic-payment-simulator/
├── app/
│   ├── core/
│   │   └── payment_rules.py
│   ├── database/
│   │   └── database.py
│   ├── tests/
│   │   ├── test_payment_rules.py
│   │   └── test_payments.py
│   ├── main.py
│   ├── payment_simulator.py
│   └── test_security.py
├── postman/
│   ├── Secure Agentic Payment Simulator API Tests.postman_collection.json
│   └── Secure Agentic Payment Simulator - Local.postman_environment.json
├── reports/
│   ├── README.md
│   └── newman-report.html
├── .gitignore
├── README.md
└── payment_simulator.py
```

## Learning Objectives

This project demonstrates practical experience with:

- Python application development
- REST API development
- Database operations using SQLite
- Payment validation and security rules
- Automated testing with pytest
- API testing with Postman
- Command-line test execution with Newman
- Test reporting and Git version control

## Disclaimer

This project is intended for learning, demonstration, and portfolio purposes. It is not a production payment system.