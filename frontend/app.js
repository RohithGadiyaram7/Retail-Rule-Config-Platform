const API_BASE = "http://127.0.0.1:8000";

function showResult(elementId, data, isError = false) {
    const el = document.getElementById(elementId);
    el.className = "result " + (isError ? "error" : "success");
    el.textContent = JSON.stringify(data, null, 2);
}

async function validateRecord() {
    const record = {
        sku: document.getElementById("sku").value,
        product_name: document.getElementById("product_name").value,
        price: parseFloat(document.getElementById("price").value),
        currency: document.getElementById("currency").value,
        barcode: document.getElementById("barcode").value
    };

    try {
        const res = await fetch(`${API_BASE}/record/validate`, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(record)
        });
        const data = await res.json();
        showResult("validateResult", data, data.status === "rejected");
    } catch (err) {
        showResult("validateResult", { error: err.message }, true);
    }
}

async function applyRules() {
    const record = {
        quantity: parseFloat(document.getElementById("quantity").value),
        daysToExpiry: parseFloat(document.getElementById("daysToExpiry").value),
        currency: document.getElementById("rulesCurrency").value
    };

    try {
        const res = await fetch(`${API_BASE}/record/apply-rules`, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(record)
        });
        const data = await res.json();
        showResult("rulesResult", data, data.errors && data.errors.length > 0);
    } catch (err) {
        showResult("rulesResult", { error: err.message }, true);
    }
}

async function loadTemplate() {
    const res = await fetch(`${API_BASE}/template`);
    const data = await res.json();
    showResult("infoResult", data);
}

async function loadRules() {
    const res = await fetch(`${API_BASE}/rules`);
    const data = await res.json();
    showResult("infoResult", data);
}

async function askAssistant() {
    const message = document.getElementById("chatInput").value;

    try {
        const res = await fetch(`${API_BASE}/chat`, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ message })
        });
        const data = await res.json();
        showResult("chatResult", data, data.confidence < 0.15);
    } catch (err) {
        showResult("chatResult", { error: err.message }, true);
    }
}