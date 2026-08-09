# 📊 Simple CSV User Manager

A web application for uploading, parsing, displaying, and managing user records from CSV files. Built with a fast **FastAPI** Python backend and a responsive **React (Vite)** frontend, supported by a multi-layered automated test suite.

---

## ✨ Features

* **CSV File Upload & Parsing:** Easily upload `.csv` datasets and parse them into dynamic JSON user records.
* **Interactive UI:** Render parsed CSV records in a clean React interface with real-time record deletion.
* **Security & Validation:** Strictly blocks non-CSV files (`.exe`, `.sh`, `.bin`) and enforces proper MIME type security.
* **Complete Test Coverage:** Implements Unit, Mocking, Integration, Security, and Playwright UI Automation tests.

---

## 🛠️ Tech Stack

* **Backend:** Python, FastAPI, Uvicorn, Pytest, pytest-mock
* **Frontend:** React, Vite, Playwright

---

## Project Architecture

```text
simple-csv-app/
├── backend/
│   ├── main.py                   # FastAPI REST API & CSV parsing logic
│   └── tests/
│       ├── test_1_unit.py        # Unit test for CSV parser
│       ├── test_2_mocking.py     # Mocking controller test
│       ├── test_3_integration.py # Multi-endpoint flow test
│       |── test_4_security.py    # Security upload restriction test
|       └── test_5_edgecases.py   # Handles malfunctioned CSVs and non
|                                   existent IDs
├── frontend/
│   ├── src/                      # React frontend source code
│   └── tests/
│       └── ui_test.spec.js       # Playwright E2E UI automation test
└── sample.csv                    # Sample dataset
```

## How to Run the Application (3 Terminals)

### TERMINAL 1 (BACKEND)
uvicorn backend.main:app --reload --port 8000

### TERMINAL 2 (BACKEND TESTING)
#### Running Backend Automated Tests:

All Tests:
* pytest backend/tests/

Individual Tests:

* Unit Test:
pytest backend/tests/test_1_unit.py
* Mocking Test:
pytest backend/tests/test_2_mocking.py
* Integration Test:
pytest backend/tests/test_3_integration.py
* Security Test:
pytest backend/tests/test_4_security.py
* Edge Cases Test:
pytest backend/tests/test_5_edge_cases.py

####  Launching App
(run these commands on Terminal 2 (command prompt)): \
cd frontend\
npm run dev -- --port 5173

### TERMINAL 3 (FRONTEND TESTING)
(run these commands on Terminal 3(command prompt)):\
cd frontend\
npx playwright test tests/ui_test.spec.js --headed




