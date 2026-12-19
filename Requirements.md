# Requirements Analysis - SmartStationery ERP

## R1: Receiving goods increases stock
- **Description:** When stock is received, the inventory quantity must increase.
- **Acceptance Criteria:** Initial stock = 0. After receiving 90 units of Blue Pen, stock must be 90.
- **Priority:** High

## R2: Delivering goods reduces stock
- **Description:** When goods are sold/delivered, the inventory quantity must decrease.
- **Acceptance Criteria:** Stock = 90. After selling 10 units, stock must be 80.
- **Priority:** High

## R3: Invoices and balances are correct
- **Description:** Invoice totals must be calculated correctly based on sales price and quantity.
- **Acceptance Criteria:** Blue Pen price = 100. Selling 10 units = Invoice total 1000.
- **Priority:** High

## R4: Sales staff cannot access accounting
- **Description:** Sales staff must not be able to view or access accounting menus.
- **Acceptance Criteria:** Sales Staff login does not show Accounting menu.
- **Priority:** High

## R5: Cannot sell more than available stock
- **Description:** System must block sales exceeding available stock.
- **Acceptance Criteria:** Stock = 80. Attempt to sell 81 units must show an error.
- **Priority:** Medium