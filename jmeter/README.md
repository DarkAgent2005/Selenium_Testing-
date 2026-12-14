# JMeter Plan for OTP API

- The plan calls `GET http://127.0.0.1:5000/api/send_otp`
- Uses 5 threads, 2 loops (example).
- Asserts: HTTP 200 and JSON has `status=ok`.
- Adjust host/port if you run Flask on a different port.
