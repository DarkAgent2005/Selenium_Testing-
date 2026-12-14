from flask import Flask, render_template, request, jsonify
import random, time

app = Flask(__name__)

# In-memory store (for demo). In production, use a DB/Redis.
STORE = {
    "otp": None,
    "expires_at": 0
}

OTP_TTL_SECONDS = 120  # 2 minutes

def generate_otp():
    return f"{random.randint(0, 999999):06d}"

@app.route("/")
def index():
    # remaining seconds for any active OTP
    now = int(time.time())
    remaining = max(0, STORE["expires_at"] - now) if STORE["otp"] else 0
    return render_template("index.html", remaining=remaining)

@app.route("/api/send_otp", methods=["GET"])
def api_send_otp():
    otp = generate_otp()
    expires_at = int(time.time()) + OTP_TTL_SECONDS
    STORE["otp"] = otp
    STORE["expires_at"] = expires_at
    return jsonify({"status": "ok", "otp": otp, "expires_at": expires_at})

@app.route("/api/latest", methods=["GET"])
def api_latest():
    # for Selenium test to fetch OTP directly (simulates read from SMS inbox)
    return jsonify({
        "otp": STORE["otp"],
        "expires_at": STORE["expires_at"],
        "now": int(time.time())
    })

@app.route("/verify", methods=["POST"])
def verify():
    code = request.form.get("otp", "").strip()
    now = int(time.time())
    if STORE["otp"] is None:
        return jsonify({"status": "fail", "message": "No OTP generated. Please request a new OTP."}), 400
    if now > STORE["expires_at"]:
        return jsonify({"status": "fail", "message": "OTP expired. Please request a new OTP."}), 400
    if code == STORE["otp"]:
        # reset on success for demo purposes
        STORE["otp"] = None
        STORE["expires_at"] = 0
        return jsonify({"status": "ok", "message": "OTP verified successfully!"})
    return jsonify({"status": "fail", "message": "Invalid OTP. Try again."}), 400

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
