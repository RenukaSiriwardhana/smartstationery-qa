# 🏪 SmartStationery QA Automation Framework

A comprehensive **Quality Assurance (QA) Automation Framework** for SmartStationery ERP (Odoo), developed using Python, PyTest, and Playwright with the Page Object Model (POM) design pattern.

This project covers UI automation, API testing, performance testing, manual testing, defect tracking, and CI/CD integration.

## 🔧 Tools & Technologies

| Category | Technology |
|---|---|
| Programming Language | Python |
| Test Framework | PyTest |
| UI Automation | Playwright |
| ERP System | Odoo (SmartStationery) |
| Design Pattern | Page Object Model (POM) |
| Test Management | Jira |
| API Testing | Postman |
| Performance Testing | k6 |
| CI/CD | GitHub Actions |
| Version Control | Git & GitHub |

## 📁 Project Structure

```text
smartstationery-qa/
│
├── pages/
│   ├── login_page.py
│   ├── inventory_page.py
│   ├── sales_page.py
│   └── users_page.py
│
├── tests/
│   ├── test_odoo.py
│   ├── test_inventory.py
│   ├── test_sales.py
│   └── test_permissions.py
│
├── performance/
│   ├── load_test.js
│   └── README.md
│
├── postman/
│   └── SmartStationery_API.postman_collection.json
│
├── .github/
│   └── workflows/
│       └── ci.yml
│
├── conftest.py
├── .env
├── .gitignore
└── README.md
```

## 🚀 Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/RenukaSiriwardhana/smartstationery-qa.git

cd smartstationery-qa
```

### 2. Install dependencies

```bash
pip install pytest playwright python-dotenv
```

### 3. Install Playwright browser

```bash
playwright install chromium
```

### 4. Configure environment variables

Create a `.env` file in the project root directory.

```env
ODOO_EMAIL=your_email
ODOO_PASSWORD=your_password
```

**Note:** Do not commit the `.env` file to GitHub. Keep credentials private.

### 5. Run automated tests

Run all test cases:

```bash
pytest tests/ -s
```

## 🧪 Test Coverage

### 1. UI Automation Testing

Automated UI test scenarios implemented using Python, PyTest, and Playwright.

| Test Case | Description | Status |
|---|---|---|
| TC-001 | Login with valid credentials | ✅ |
| TC-002 | Inventory stock validation (Blue Pen = 80) | ✅ |
| TC-003 | Sales Order creation (Customer + Product + Quantity) | ✅ |
| BUG-001 | Invoice total is 1180 instead of 1000 due to 18% default tax | 🐛 |
| BUG-002 | System allows selling 81 units when available stock is 80 | 🐛 |
| TC-004 | Sales Staff cannot access Accounting | ✅ |

### 2. API Testing – Postman

API testing performed using Postman and the Odoo JSON-2 API.

**Test coverage:**

- Product retrieval using Odoo JSON-2 API.
- API authentication using API Key.
- Bearer Token authentication.
- Product data validation.

**API Endpoint:**

```http
POST /json/2/product.product/search_read
```

**Postman Collection:**

`postman/SmartStationery_API.postman_collection.json`

### 3. Performance Testing – k6

Performance testing conducted to evaluate API behavior under concurrent user load.

**Test Configuration:**

| Parameter | Result |
|---|---|
| Tool | k6 |
| Endpoint | POST /json/2/product.product/search_read |
| Virtual Users | 20 |
| Test Duration | 90 seconds |
| Total Requests | 700 |
| Failed Requests | 536 |
| Error Rate | 76.57% |
| p(95) Response Time | 332 ms |

**Result:**

❌ The API experienced a 76.57% error rate under the tested load.

**Defect Identified:** BUG-003

Full performance report: [View Performance Testing Report](performance/README.md)

## 🐛 Defects Identified

Three defects were identified during the testing process.

| Bug ID | Description | Severity | Testing Source |
|---|---|---|---|
| BUG-001 | Invoice total is 1180 instead of 1000 due to 18% default tax | High | Manual + Automation |
| BUG-002 | System allows selling 81 units when stock is only 80 | High | Manual + Automation |
| BUG-003 | API experiences a 76.57% error rate under 20 concurrent users | High | k6 Performance Testing |

**Defect Management:** All identified defects are documented and tracked using Jira.

## 📋 Manual Testing – Jira

Manual testing activities are managed through Jira.

**Testing Deliverables:**

- Requirements: R1–R5
- Test Cases: TC-001 to TC-005
- Bug Reports: BUG-001, BUG-002, BUG-003

**Jira Board:** [SmartStationery QA Board](https://rsiriwardhana922.atlassian.net/jira/software/projects/KAN/boards/2)

## ⚙️ CI/CD Integration – GitHub Actions

GitHub Actions is integrated to automate test execution.

**Pipeline Features:**

- Automatically runs tests on every push to the `main` branch.
- Executes automated tests using PyTest.
- Runs Playwright in headless mode.
- Uses `CI=true` to enable CI-specific execution settings.

**Workflow File:**

```text
.github/workflows/ci.yml
```

**GitHub Actions Status:**

![GitHub Actions](https://github.com/RenukaSiriwardhana/smartstationery-qa/actions/workflows/ci.yml/badge.svg)

[View GitHub Actions Workflow](https://github.com/RenukaSiriwardhana/smartstationery-qa/actions/workflows/ci.yml)

## 📊 Project Highlights

- Implemented UI automation using Python, PyTest, and Playwright.
- Applied Page Object Model (POM) for maintainable test automation.
- Tested real-world ERP workflows, including login, inventory, and sales.
- Performed API testing using Postman.
- Conducted load testing using k6.
- Identified and documented three software defects.
- Managed requirements, test cases, and defects using Jira.
- Integrated automated testing into a GitHub Actions CI/CD pipeline.

## 🔗 Project Links

| Resource | Link |
|---|---|
| GitHub Repository | [SmartStationery QA](https://github.com/RenukaSiriwardhana/smartstationery-qa) |
| Jira Board | [SmartStationery QA Board](https://rsiriwardhana922.atlassian.net/jira/software/projects/KAN/boards/2) |
| GitHub Actions | [CI/CD Workflow](https://github.com/RenukaSiriwardhana/smartstationery-qa/actions/workflows/ci.yml) |
| Performance Report | [k6 Performance Report](performance/README.md) |

---

**QA Automation Enthusiast | Python | Playwright | PyTest | API Testing | Performance Testing**

