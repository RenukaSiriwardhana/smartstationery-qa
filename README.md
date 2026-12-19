# SmartStationery QA Automation Framework

QA Automation framework for **SmartStationery ERP (Odoo)** using **Python, PyTest, and Playwright** with Page Object Model (POM).

## 🔧 Tools Used
- Python
- PyTest
- Playwright
- Odoo (ERP System)
- Jira (Test Management)

## 📁 Project Structure
smartstationery-qa/
├── pages/
│ ├── login_page.py
│ └── inventory_page.py
├── tests/
│ ├── test_odoo.py
│ └── test_inventory.py
├── conftest.py
├── .env (not committed)
├── .gitignore
└── README.md


## 🚀 How to Run Tests

### 1. Install dependencies
```bash
pip install pytest playwright python-dotenv
playwright install chromium

2. Create .env file
ODOO_EMAIL=your_email
ODOO_PASSWORD=your_password

3. Run tests
pytest tests/ -s

✅ Test Coverage
Login (valid credentials)

Inventory stock validation (Blue Pen = 80)

🐛 Bugs Found (Manual Testing)
BUG-001: Invoice total 1180 instead of 1000 (18% default tax)

BUG-002: System allows selling 81 units when stock is 80

📋 Manual Testing
Requirements: R1-R5 (Jira)

Test Cases: TC-001 to TC-005 (Jira)

Bug Reports: BUG-001, BUG-002 (Jira)

⚙️ CI/CD Pipeline
GitHub Actions runs all tests on every push to main.

Headless mode is enabled automatically in CI (CI=true).

Workflow file: .github/workflows/ci.yml

🔗 Links
Jira Board: SmartStationery QA Board

GitHub Repo: smartstationery-qa

