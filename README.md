<<<<<<< HEAD
# Bajaj Finserv Health | Qualifier 1 | PYTHON

## Candidate Details

| Field   | Value                                 |
|---------|---------------------------------------|
| Name    | Jigyasha Jain                         |
| Reg No  | 0827CS231118                          |
| Email   | jigyashajain230484@acropolis.in       |

---

## Problem Statement

- **Step 1**: POST to `generateWebhook/PYTHON` with candidate details → receive `webhook` URL + `accessToken`.
- **Step 2**: Last digit of `regNo` is `8` (even) → **Question 2**.
- **Step 3**: Submit the SQL solution to the webhook URL with `Authorization: <accessToken>` header.

---

## SQL Query (Question 2 — Even regNo)

Find all doctors who have earned a **total fee > ₹50,000** from consultations,
along with the **total number of patients** they consulted, ordered by total earnings descending.

```sql
SELECT 
    d.doctorName,
    d.specialisation,
    COUNT(DISTINCT c.patientId) AS totalPatients,
    SUM(c.fees) AS totalEarnings
FROM CONSULTATION_DETAILS c
JOIN DOCTOR_DETAILS d ON c.doctorId = d.doctorId
GROUP BY d.doctorId, d.doctorName, d.specialisation
HAVING SUM(c.fees) > 50000
ORDER BY totalEarnings DESC
```

---

## How to Run

```bash
pip install requests
python solution.py
```

No environment variables or external config needed — credentials are embedded per the task specification.

---

## File Structure

```
.
├── solution.py   # Main entry point
└── README.md
```

---

## API Flow

```
POST https://bfhldevapigw.healthrx.co.in/hiring/generateWebhook/PYTHON
  Body: { name, regNo, email }
  → Response: { webhook, accessToken }

POST <webhook>
  Headers: Authorization: <accessToken>
  Body: { "finalQuery": "<SQL>" }
  → Response: { "success": true, "message": "Webhook processed successfully" }
```
=======
# new-api
>>>>>>> 9726af44fd0d213d6c0fa55a9eb014c40cf7444c
