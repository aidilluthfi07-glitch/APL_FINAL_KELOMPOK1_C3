import http from 'k6/http';
import { check } from 'k6';
import { Counter } from 'k6/metrics';

const successfulKrs = new Counter('successful_krs_open');
const messageLoss = new Counter('message_loss');

export const options = {
  scenarios: {
    qa03_peak_load: {
      executor: 'constant-arrival-rate',
      rate: 50,
      timeUnit: '1s',
      duration: '60s',
      preAllocatedVUs: 50,
      maxVUs: 150,
    },
  },
  thresholds: {
    http_req_duration: ['p(95)<5000'],
    http_req_failed: ['rate<0.01'],
    dropped_iterations: ['count==0'],
    successful_krs_open: ['count>0'],
    message_loss: ['count==0'],
  },
};

export default function () {
  const id = `T28-${__VU}-${__ITER}-${Date.now()}`;
  const payload = JSON.stringify({
    transaction_id: id,
    status: 'PAID',
    channel: 'QRIS',
    amount: 1500000,
  });

  const response = http.post('http://127.0.0.1:8080/webhook', payload, {
    headers: { 'Content-Type': 'application/json' },
    timeout: '10s',
  });

  let body = {};
  try {
    body = response.json();
  } catch (_) {
    body = {};
  }

  const accepted = check(response, {
    'HTTP 200 diterima': (r) => r.status === 200,
    'callback diterima': () => body.accepted === true,
    'status pembayaran LUNAS': () => body.payment_status === 'LUNAS',
    'akses KRS terbuka': () => body.krs_open === true,
  });

  if (accepted) {
    successfulKrs.add(1);
  } else {
    messageLoss.add(1);
  }
}
