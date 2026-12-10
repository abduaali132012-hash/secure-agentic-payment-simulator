# Secure Agentic Payment Simulator

A Python project that simulates secure payment processing with merchant authorization, transaction limits, human approval, and API testing.

## Project Overview

The **Secure Agentic Payment Simulator** demonstrates how payment rules and security checks can be implemented in a Python application. It provides a command-line simulator and a REST API built with FastAPI, with payment records stored in a local SQLite database.

> **Important:** This is an educational simulation. It does not process real payments or connect to banks or payment providers.

## Features

- Merchant authorization checks
- Maximum transaction limit
- Daily spending limit
- Human approval for transactions above a configured threshold
- Payment creation and retrieval
- Protection against modifying existing payment records
- Soft deletion of payment records
- SQLite database integration
- Automated tests with `pytest`
- API testing with Postman and Newman
- HTML test report generation

## Technology Stack

- Python
- FastAPI
- SQLite
- `pytest`
- Postman
- Newman
- Newman HTML Extra Reporter

## Payment Rules

| Rule | Configuration |
| :--- | :--- |
| Maximum transaction amount | `$500` |
| Daily spending limit | `$1,000` |
| Human approval threshold | Above `$300` |
| Authorized merchants | `Amazon`, `Dell`, `Microsoft` |

These are simulation rules configured in the project, not real payment-provider policies.

## API Endpoints

| Method | Endpoint | Purpose |
| :--- | :--- | :--- |
| `GET` | `/` | API root |
| `GET` | `/health` | Health check |
| `POST` | `/payments` | Create a payment |
| `GET` | `/payments` | Retrieve payment records |
| `GET` | `/payments/{payment_id}` | Retrieve one payment |
| `PUT` | `/payments/{payment_id}` | Protected update operation |
| `DELETE` | `/payments/{payment_id}` | Soft-delete a payment |

## Run the Project Locally

### 1. Clone the repository

```powershell
git clone https://github.com/abduaali132012-hash/secure-agentic-payment-simulator.git
cd secure-agentic-payment-simulator