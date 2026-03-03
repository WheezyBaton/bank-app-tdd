# Bank App API (TDD & BDD Project)

A simple, educational backend application simulating a banking system, built with Python and Flask. This project was developed with a strong emphasis on **Test-Driven Development (TDD)**, **Behavior-Driven Development (BDD)**, and Continuous Integration (CI).

## 🚀 Features

The application provides a RESTful API to manage bank accounts and perform financial operations. It supports two types of accounts:

* **Personal Accounts:**
  * Creation with PESEL length validation.
  * Promotional code support (adds bonus funds based on the age extracted from the PESEL).
  * Standard and Fast Transfers (fast transfers include a 1 PLN commission fee).
  * Credit evaluation logic (requires the last 3 transactions to be deposits, or the sum of the last 5 transactions to be greater than the loan amount).
* **Company Accounts:**
  * Creation with NIP length validation.
  * Real-time NIP verification using the external Polish Ministry of Finance (MF) API (`wl-test.mf.gov.pl`).
  * Standard and Fast Transfers (fast transfers include a 5 PLN commission fee).
  * Specific credit evaluation (requires sufficient balance and a specific ZUS transfer history).
* **General:**
  * In-memory account registry (`AccountsRegistry`).
  * Mocked SMTP client integration for sending account history via email.

## 🛠️ Tech Stack

* **Language:** Python 3.9
* **Web Framework:** Flask
* **HTTP Client:** Requests
* **Testing:**
  * `unittest` (Standard Python testing framework)
  * `parameterized` (For data-driven testing)
  * `behave` (For Behavior-Driven Development / Gherkin syntax)
  * `coverage` (For measuring code coverage)
* **CI/CD:** GitHub Actions (Flake8 linting and automated tests)

## 📦 Installation & Setup

**Prerequisites:** Make sure you have Python 3.9 or higher installed.

1. **Clone the repository:**
  ```bash
  git clone [https://github.com/WheezyBaton/bank-app-tdd.git](https://github.com/WheezyBaton/bank-app-tdd.git)
  cd bank-app-tdd
  ```

2. **Create and activate a virtual environment (recommended):**
  ```bash
  python -m venv venv

  # On macOS/Linux
  source venv/bin/activate

  # On Windows
  venv\Scripts\activate
  ```


3. **Install the dependencies:**
  *Note: The requirements file is named `requirments.txt` in the repository.*
  ```bash
  pip install -r requirments.txt
  pip install flask requests behave
  ```



## ⚙️ Running the Application

To start the local Flask development server, run the following command from the root directory:

```bash
python -m flask --app app/api.py run
```

The API will be available at `http://127.0.0.1:5000`.

## 📡 API Endpoints Summary

* `POST /api/accounts` - Create a new account.
* `GET /api/accounts/count` - Get the total number of registered accounts.
* `GET /api/accounts/<pesel>` - Retrieve account details by PESEL.
* `PATCH /api/accounts/<pesel>` - Update account details (name, surname, balance).
* `DELETE /api/accounts/<pesel>` - Delete an account.
* `POST /api/accounts/<pesel>/transfer` - Perform a transfer (`incoming`, `outgoing`, or `express`).

## 🧪 Testing

This project maintains a very high test coverage standard.

**Run Unit Tests:**

```bash
python -m unittest discover -s ./app/tests -p 'test_*.py'
```

**Run API Tests:**
*Ensure the Flask server is running before executing API tests.*

```bash
python -m unittest discover -s ./app/api_tests -p 'test_*.py'
```

**Run Tests with Coverage:**

```bash
coverage run -m unittest discover
coverage report -m
```

**Run BDD (Behavior-Driven) Tests:**
*Ensure the Flask server is running before executing Behave tests.*

```bash
behave
```
