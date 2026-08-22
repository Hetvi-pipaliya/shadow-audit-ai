# 🛡️ Shadow-Audit AI
### Autonomous Webhook Sentinel & Fraud Defense Grid

Shadow-Audit AI is a lightweight, real-time fraud detection layer designed to sit in front of payment webhooks (e.g. Razorpay) and autonomously flag anomalous transactions using behavioral fingerprinting — without relying on static, rule-based thresholds.

---

## 🚨 The Problem

Traditional fraud detection systems rely on **static rules** (e.g. "block if amount > X"). These rules fail against:
- Coordinated, multi-stage fraud rings
- Velocity-based attacks (many small transactions in quick succession)
- Behavioral anomalies that don't fit a single hardcoded threshold

## 💡 The Solution

Shadow-Audit AI intercepts every incoming payment webhook and runs it through a decoupled, asynchronous analysis pipeline that:

1. Extracts behavioral features from each transaction (email, amount, currency, timestamp)
2. Builds a real-time fingerprint per user — tracking transaction velocity (frequency in the last 60s) and deviation from their historical average amount
3. Calculates a dynamic risk score (0–1) based on these signals
4. Makes an autonomous decision — ALLOW, REVIEW, or BLOCK — before the transaction settles

All of this happens in milliseconds, with zero manual rule configuration required.

---

## ⚙️ Architecture

Razorpay Webhook → FastAPI Receiver (/webhook/razorpay) → Feature Extraction → Behavioral Fingerprint (velocity + amount deviation) → Risk Scoring Engine (0–1 score) → Decision: ALLOW / REVIEW / BLOCK → Live Dashboard (real-time)

**Tech Stack:** FastAPI · Python (async) · In-memory behavioral state store · Vanilla JS live dashboard

---

## ✨ Features

- ⚡ Real-time webhook interception — decoupled, non-blocking async processing
- 🧠 Behavioral fingerprinting — per-user velocity & spend-pattern tracking
- 🎯 Dynamic risk scoring — explainable decisions with human-readable reasons
- 📊 Live auto-updating dashboard — color-coded ALLOW / REVIEW / BLOCK view
- 🖱️ One-click demo simulation — simulate normal & fraudulent transaction patterns instantly

---

## 🚀 Getting Started

### 1. Clone the repo
git clone https://github.com/Hetvi-pipaliya/shadow-audit-ai.git
cd shadow-audit-ai


### 2. Set up a virtual environment

python -m venv venv
venv\Scripts\activate


### 3. Install dependencies
pip install -r requirements.txt


### 4. Run the server

uvicorn app.main:app --reload


### 5. Open the live dashboard

http://127.0.0.1:8000/dashboard

Click "Simulate Normal Transaction" or "Simulate Fraud Attack" to see real-time risk scoring in action.

---

## 🔍 How Fraud Is Detected

| Signal | What it measures | Trigger |
|---|---|---|
| Velocity | Number of transactions from the same user in the last 60 seconds | High velocity → suspicious bot-like behavior |
| Amount Deviation | How far the current transaction amount is from the user's historical average | Large deviation → potential account takeover / anomalous spend |
| First-time high value | New user's very first transaction being unusually large | Mild risk flag |

Risk score mapping:
- `< 0.3` → ALLOW
- `0.3 – 0.59` → REVIEW
- `≥ 0.6` → BLOCK

---

## 📡 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Health check |
| POST | `/webhook/razorpay` | Receives and analyzes a payment webhook |
| GET | `/events` | Returns all processed events with risk assessments |
| GET | `/dashboard` | Live visual dashboard |

---
## ⚡ Performance

Benchmarked locally by sending 100 sequential requests to the webhook endpoint:

| Metric | Value |
|---|---|
| Pure risk-scoring computation | ~0.1 ms |
| Average end-to-end request time | 7.5 ms |
| Estimated throughput (single-threaded, sequential) | ~133 requests/sec |

*Note: This was tested sequentially on a local machine, not under concurrent load. Since the pipeline is fully async, real-world throughput with concurrent requests and a proper load-testing setup (e.g. Locust) would likely be significantly higher.*

---
## 🔮 Future Scope

- Persistent storage (Redis/PostgreSQL) instead of in-memory state
- Real Razorpay signature verification for production webhooks
- ML-based anomaly detection model replacing rule-weighted scoring
- Multi-agent isolation per merchant for large-scale, multi-tenant monitoring

---

## 👩‍💻 Built by

Hetvi Pipaliya — built for the Razorpay AI Internship submission (Open Track)