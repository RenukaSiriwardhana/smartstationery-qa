import http from 'k6/http';
import { check, sleep } from 'k6';

export const options = {
  stages: [
    { duration: '30s', target: 10 },  // 10 users දක්වා
    { duration: '30s', target: 20 },  // 20 users දක්වා
    { duration: '30s', target: 0 },   // 0 users දක්වා (cool down)
  ],
  thresholds: {
    http_req_duration: ['p(95)<3000'], // 95% requests < 3s
    http_req_failed: ['rate<0.05'],    // errors < 5%
  },
};

const API_KEY = __ENV.ODOO_API_KEY;
const DB_NAME = __ENV.ODOO_DB;

export default function () {
  const url = 'https://smartstationeryrs.odoo.com/json/2/product.product/search_read';
  const payload = JSON.stringify({
    domain: [],
    fields: ['name', 'list_price', 'qty_available'],
    limit: 5,
  });

  const headers = {
    'Content-Type': 'application/json',
    'Authorization': `bearer ${API_KEY}`,
    'X-Odoo-Database': DB_NAME,
  };

  const res = http.post(url, payload, { headers });

  check(res, {
    'status is 200': (r) => r.status === 200,
    'response time < 3s': (r) => r.timings.duration < 3000,
  });

  sleep(1);
}