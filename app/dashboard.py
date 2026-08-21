from fastapi.responses import HTMLResponse

def get_dashboard_html():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Shadow-Audit AI Dashboard</title>
        <style>
            body { font-family: Arial, sans-serif; background: #0f172a; color: #e2e8f0; padding: 20px; }
            h1 { color: #38bdf8; }
            .btn-row { margin: 20px 0; }
            button {
                background: #38bdf8; color: #0f172a; border: none; padding: 10px 18px;
                margin-right: 10px; border-radius: 6px; font-weight: bold; cursor: pointer;
            }
            button:hover { background: #0ea5e9; }
            .btn-fraud { background: #f87171; }
            .btn-fraud:hover { background: #ef4444; }
            table { width: 100%; border-collapse: collapse; margin-top: 20px; }
            th, td { padding: 10px; text-align: left; border-bottom: 1px solid #334155; }
            th { background: #1e293b; }
            .ALLOW { color: #4ade80; font-weight: bold; }
            .REVIEW { color: #facc15; font-weight: bold; }
            .BLOCK { color: #f87171; font-weight: bold; }
        </style>
        <script>
            async function loadEvents() {
                const res = await fetch('/events');
                const data = await res.json();
                let rows = "";
                data.events.slice().reverse().forEach(e => {
                    const fp = e.fingerprint || {};
                    const risk = e.risk_assessment || {};
                    rows += `<tr>
                        <td>${fp.email || '-'}</td>
                        <td>₹${fp.current_amount || 0}</td>
                        <td>${fp.velocity || 0}</td>
                        <td>${fp.amount_deviation || 0}</td>
                        <td>${risk.risk_score || 0}</td>
                        <td class="${risk.decision}">${risk.decision || '-'}</td>
                    </tr>`;
                });
                document.getElementById("eventBody").innerHTML = rows;
                document.getElementById("total").innerText = data.total_events;
            }

            async function sendTxn(email, amount) {
                await fetch('/webhook/razorpay', {
                    method: 'POST',
                    headers: {'Content-Type': 'application/json'},
                    body: JSON.stringify({
                        event: "payment.captured",
                        payload: { payment: { entity: {
                            id: "pay_" + Math.random().toString(36).substring(7),
                            amount: amount,
                            currency: "INR",
                            email: email
                        }}}
                    })
                });
                loadEvents();
            }

            async function simulateNormal() {
                await sendTxn("demo_user@example.com", 20000 + Math.floor(Math.random()*5000));
            }

            async function simulateFraud() {
                const email = "fraud_demo@example.com";
                await sendTxn(email, 21000);
                await new Promise(r => setTimeout(r, 300));
                await sendTxn(email, 22000);
                await new Promise(r => setTimeout(r, 300));
                await sendTxn(email, 19500);
                await new Promise(r => setTimeout(r, 300));
                await sendTxn(email, 23000);
                await new Promise(r => setTimeout(r, 300));
                await sendTxn(email, 900000);
            }

            setInterval(loadEvents, 2000);
            window.onload = loadEvents;
        </script>
    </head>
    <body>
        <h1>🛡️ Shadow-Audit AI — Live Fraud Sentinel</h1>
        <p>Total Events Processed: <b id="total">0</b></p>

        <div class="btn-row">
            <button onclick="simulateNormal()">Simulate Normal Transaction</button>
            <button class="btn-fraud" onclick="simulateFraud()">Simulate Fraud Attack</button>
        </div>

        <table>
            <thead>
                <tr>
                    <th>Email</th><th>Amount</th><th>Velocity</th><th>Deviation</th><th>Risk Score</th><th>Decision</th>
                </tr>
            </thead>
            <tbody id="eventBody"></tbody>
        </table>
    </body>
    </html>
    """