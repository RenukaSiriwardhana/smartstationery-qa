# Performance Testing - SmartStationery API

k6 load test for the SmartStationery (Odoo) API endpoint.

## 🎯 Test Objective
Measure API response time and reliability under concurrent load.

## 🧪 Test Setup
- **Tool:** k6
- **Endpoint:** `POST /json/2/product.product/search_read`
- **Auth:** Bearer API Key
- **Load Profile:** 3 stages over 1m 30s
  - Ramp up to 10 VUs (30s)
  - Ramp up to 20 VUs (30s)
  - Ramp down to 0 VUs (30s)
- **Think Time:** 1s between requests

## 📊 Results

### Thresholds
| Metric | Threshold | Actual | Status |
|---|---|---|---|
| `http_req_duration` (p95) | < 3000ms | 332.31ms | ✅ PASS |
| `http_req_failed` | < 5% | 76.57% | ❌ FAIL |

### Summary
- **Total Requests:** 700
- **Successful (200 OK):** 164 (23%)
- **Failed:** 536 (76.57%)
- **Avg Response Time:** 279.88ms
- **p(95) Response Time:** 332.31ms
- **Max Response Time:** 589.15ms
- **Throughput:** 7.70 req/s
- **Max Virtual Users:** 20

## 🐛 Finding

**BUG-003: API fails under load (76% failure rate at 20 concurrent users)**

- **Severity:** High
- **Cause:** Odoo trial API rate limiting / server capacity
- **Impact:** Under concurrent load, 76% of API requests fail.
- **Recommendation:** Investigate rate limits, add retry logic, or scale server resources.

## 🚀 How to Run

```bash
k6 run -e ODOO_API_KEY=YOUR_KEY -e ODOO_DB=smartstationeryrs performance/load_test.js