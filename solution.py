import requests
import json

# ─────────────────────────────────────────────
#  STEP 1 – Generate Webhook
# ─────────────────────────────────────────────
GENERATE_URL = "https://bfhldevapigw.healthrx.co.in/hiring/generateWebhook/PYTHON"

payload = {
    "name": "Jigyasha Jain",
    "regNo": "0827CS231118",
    "email": "jigyashajain230484@acropolis.in"
}

print("[*] Sending POST to generate webhook...")
gen_response = requests.post(GENERATE_URL, json=payload, timeout=30)
gen_data = gen_response.json()

print("[+] Response received:")
print(json.dumps(gen_data, indent=2))

webhook_url  = gen_data["webhook"]
access_token = gen_data["accessToken"]

print(f"\n[>] Webhook URL : {webhook_url}")
print(f"[>] Access Token: {access_token}")

# ─────────────────────────────────────────────
#  STEP 2 – Choose Query
#  regNo = "0827CS231118"  → last digit = 8 (EVEN) → Question 2
#
#  Question 2 (even last digit):
#  Find doctors who have earned a total fee > 50,000,
#  along with the total number of patients they consulted.
#  Order by total earnings descending.
# ─────────────────────────────────────────────

final_query = """SELECT 
    d.doctorName,
    d.specialisation,
    COUNT(DISTINCT c.patientId) AS totalPatients,
    SUM(c.fees) AS totalEarnings
FROM CONSULTATION_DETAILS c
JOIN DOCTOR_DETAILS d ON c.doctorId = d.doctorId
GROUP BY d.doctorId, d.doctorName, d.specialisation
HAVING SUM(c.fees) > 50000
ORDER BY totalEarnings DESC""".strip()

print("\n[SQL] Final SQL Query:")
print(final_query)

# ─────────────────────────────────────────────
#  STEP 3 – Submit to Webhook
# ─────────────────────────────────────────────
headers = {
    "Authorization": access_token,
    "Content-Type": "application/json"
}

submit_body = {"finalQuery": final_query}

print("\n[>>] Submitting solution to webhook...")
submit_response = requests.post(webhook_url, headers=headers, json=submit_body, timeout=30)

print(f"[HTTP] Status Code : {submit_response.status_code}")
try:
    print("[RES] Response     :", json.dumps(submit_response.json(), indent=2))
except Exception:
    print("[RES] Response     :", submit_response.text)
