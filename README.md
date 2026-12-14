# STQA (Automation Testing): Automated Testing of OTP Workflow and Expiry Handling Using Selenium and Mock SMS API (with JMeter)

This project demonstrates an **end-to-end OTP workflow** with:
- A beautiful **Flask UI** that simulates a product login/verification screen.
- A built-in **Mock SMS API** to generate & store OTPs (with expiry handling).
- **Selenium + Pytest** functional test that opens the UI, requests an OTP, retrieves it from the API, enters it, and verifies success.
- A **JMeter** test plan (**.jmx**) for load and API assertions over the OTP generation endpoint.
- One-click **run scripts** to launch the app and run tests with clear **PASSED** output on the terminal.

> Tech used: Python (Flask, Selenium, Pytest, Requests), JMeter (for API/load tests), HTML/Tailwind for the UI.

---

## Quick Start

### 0) Prereqs
- Python 3.10+
- Google Chrome installed
- **JMeter** installed (to run the .jmx plan) – or open it in JMeter GUI.
- Recommended: a virtual environment (venv)

### 1) Install Python deps
```bash
cd stqa-otp-automation
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
```

### 2) Run the app (UI + Mock SMS API)
```bash
# from the project root
python ui/app.py
```
- The app will start at **http://127.0.0.1:5000**.
- Open it in your browser to see the **attractive OTP UI**.

### 3) Run Selenium tests (show PASSED on terminal)
In a separate terminal, with the app still running:
```bash
pytest -q
```
You should see output ending with something like:
```
1 passed in 10.21s
```

Or run the helper script:
```bash
# macOS/Linux
bash run_tests.sh

# Windows
run_tests.bat
```

### 4) Run the JMeter plan
Open **jmeter/otp_workflow.jmx** in JMeter GUI **or** run non-GUI:
```bash
jmeter -n -t jmeter/otp_workflow.jmx -l jmeter/results.jtl
```
- The test plan hits `GET /api/send_otp` with simple checks.
- View results in JMeter or in the generated `.jtl` log.

---

## Project Structure

```
stqa-otp-automation/
├─ ui/
│  ├─ app.py                # Flask app (UI + Mock SMS API)
│  └─ templates/
│     └─ index.html         # Attractive UI
├─ selenium_tests/
│  └─ test_otp_workflow.py  # Selenium + Pytest
├─ jmeter/
│  ├─ otp_workflow.jmx      # JMeter API/load plan
│  └─ README.md
├─ run_tests.sh             # Convenience runner (bash)
├─ run_tests.bat            # Convenience runner (Windows)
├─ requirements.txt         # Python deps
└─ README.md
```

---

## Notes on OTP & Expiry
- The mock API stores an OTP and an **expiry timestamp** (default: 2 minutes).
- The UI shows a timer; once expired, verification will fail and you must request a new OTP.

---

## Troubleshooting
- If Selenium says it can't find Chrome: make sure Google Chrome is installed.
- If you have a corporate proxy or no internet, install a matching **chromedriver** manually and set PATH.
- If `5000` port is busy, edit the `app.run(...)` line in `ui/app.py` to another port and adjust the pytest base URL accordingly.
