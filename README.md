# 🏪 SmartStationery QA Automation Framework

QA Automation framework for **SmartStationery ERP (Odoo)** using **Python, PyTest, and Playwright** with **Page Object Model (POM)**.

---

## 🔧 Tools & Technologies

- **Language:** Python
- **Test Framework:** PyTest
- **Automation Tool:** Playwright
- **ERP System:** Odoo (SmartStationery)
- **Test Management:** Jira
- **API Testing:** Postman
- **CI/CD:** GitHub Actions
- **Version Control:** Git & GitHub

---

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
├── postman/
│   └── SmartStationery_API.postman_collection.json
│
├── .github/
│   └── workflows/
│       └── ci.yml
│
├── conftest.py
├── .env (not committed)
├── .gitignore
└── README.md
```

---

## 🚀 How to Run Tests

### 1. Install dependencies
```bash
pip install pytest playwright python-dotenv
playwright install chromium
```

### 2. Create `.env` file
```env
ODOO_EMAIL=your_email
ODOO_PASSWORD=your_password
```

### 3. Run tests
```bash
pytest tests/ -s
```

---

## ✅ Test Coverage

### UI Automation
- ✅ Login (valid credentials)
- ✅ Inventory stock validation (Blue Pen = 80)
- ✅ Sales Order creation (Customer + Product + Quantity)
- ✅ BUG-001: Invoice total 1180 instead of 1000 (18% default tax)
- ✅ BUG-002: System allows selling 81 units when stock is 80
- ✅ TC-004: Sales Staff cannot access Accounting

### API Testing (Postman)
- ✅ Products via Odoo JSON-2 API (`/json/2/product.product/search_read`)
- ✅ Authentication using API Key (Bearer token)

---

## 🐛 Bugs Found (Manual Testing)

| Bug ID | Description | Severity |
|---|---|---|
| BUG-001 | Invoice total 1180 instead of 1000 (18% default tax) | High |
| BUG-002 | System allows selling 81 units when stock is 80 | High |

---

## 📋 Manual Testing

- **Requirements:** R1–R5 (Jira)
- **Test Cases:** TC-001 to TC-005 (Jira)
- **Bug Reports:** BUG-001, BUG-002 (Jira)

---

## ⚙️ CI/CD Pipeline

- GitHub Actions runs all tests on every push to `main`.
- Headless mode is enabled automatically in CI (`CI=true`).
- Workflow file: `.github/workflows/ci.yml`
- Status badge:

![CI](https://github.com/RenukaSiriwardhana/smartstationery-qa/actions/workflows/ci.yml/badge.svg)

---

## 🔗 Links

- **Jira Board:** [SmartStationery QA Board](https://rsiriwardhana922.atlassian.net/jira/software/projects/KAN/boards/2)
- **GitHub Repo:** [smartstationery-qa](https://github.com/RenukaSiriwardhana/smartstationery-qa)

---

## 👤 Author

**Renuka Siriwardhana**  
QA Automation Enthusiast | Python | Playwright | Odoo