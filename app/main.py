from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse, HTMLResponse
import uvicorn
import time
from app.fingerprint import extract_features, build_fingerprint
from app.detector import calculate_risk_score
from app.dashboard import get_dashboard_html

app = FastAPI(title="Shadow-Audit AI - Webhook Sentinel")

received_events = []

@app.get("/")
def health_check():
    return {"status": "Shadow-Audit AI is running", "time": time.time()}

@app.post("/webhook/razorpay")
async def receive_webhook(request: Request):
    payload = await request.json()

    features = extract_features(payload)
    fingerprint = build_fingerprint(features)
    risk = calculate_risk_score(fingerprint)

    event = {
        "received_at": time.time(),
        "payload": payload,
        "fingerprint": fingerprint,
        "risk_assessment": risk
    }
    received_events.append(event)

    print(f"[WEBHOOK] {fingerprint['email']} | Score: {risk['risk_score']} | Decision: {risk['decision']}")

    return JSONResponse(
        status_code=200,
        content={
            "message": "Webhook received",
            "decision": risk["decision"],
            "risk_score": risk["risk_score"],
            "reasons": risk["reasons"]
        }
    )

@app.get("/events")
def get_events():
    return {"total_events": len(received_events), "events": received_events}

@app.get("/dashboard", response_class=HTMLResponse)
def dashboard():
    return get_dashboard_html()


if __name__ == "__main__":
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)