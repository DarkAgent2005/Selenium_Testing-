import time, requests, os
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

BASE_URL = os.environ.get("APP_BASE_URL", "http://127.0.0.1:5000")
AUTOMATION_DELAY_SECONDS = float(os.environ.get("AUTOMATION_DELAY_SECONDS", "1.5"))

def pause_between_steps():
    time.sleep(AUTOMATION_DELAY_SECONDS)

def test_otp_end_to_end():
    # Pre-fetch an OTP to ensure we have a value (also validates API is up)
    r = requests.get(f"{BASE_URL}/api/send_otp")
    r.raise_for_status()

    # Get latest OTP like reading it from SMS inbox
    otp = requests.get(f"{BASE_URL}/api/latest").json()["otp"]
    assert otp is not None and len(otp) == 6

    # Spin up Chrome
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    driver.set_window_size(1200, 900)
    try:
        driver.get(BASE_URL)
        pause_between_steps()

        # Enter OTP
        otp_input = driver.find_element(By.ID, "otp")
        otp_input.clear()
        pause_between_steps()
        otp_input.send_keys(otp)
        pause_between_steps()

        # Click verify
        driver.find_element(By.ID, "verifyBtn").click()
        pause_between_steps()

        # Confirm via API that OTP was consumed (reset to None on success)
        latest = requests.get(f"{BASE_URL}/api/latest").json()
        assert latest["otp"] is None

    finally:
        driver.quit()
