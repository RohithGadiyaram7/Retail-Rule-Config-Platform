"""
main.py
FastAPI backend that exposes label template validation, business rule
evaluation, and AI troubleshooting assistant as REST API endpoints.
This is the core of the platform.
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional
import json

from validators import validate_label_template, validate_customer_data
from rules_engine import load_rules, apply_rules
from ai_assistant import TroubleshootingAssistant

app = FastAPI(title="ConfigStudio API", version="1.0")

# Allow the frontend (plain HTML/JS running on a different port) to call this API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load template + rules + AI assistant once at startup
with open("../data/sample_label_template.json") as f:
    TEMPLATE = json.load(f)

RULES = load_rules("../data/sample_business_rules.xml")
ASSISTANT = TroubleshootingAssistant("../data/knowledge_base.json")


class CustomerRecord(BaseModel):
    sku: Optional[str] = None
    product_name: Optional[str] = None
    price: Optional[float] = None
    currency: Optional[str] = None
    barcode: Optional[str] = None
    quantity: Optional[float] = None
    daysToExpiry: Optional[float] = None


class ChatQuery(BaseModel):
    message: str


@app.get("/")
def root():
    return {"status": "ConfigStudio API running"}


@app.get("/template")
def get_template():
    """Returns the currently loaded label template."""
    return TEMPLATE


@app.get("/template/validate")
def validate_template():
    """Validates the structural correctness of the loaded template."""
    return validate_label_template(TEMPLATE)


@app.post("/record/validate")
def validate_record(record: CustomerRecord):
    """
    Validates a single customer data record against the label template.
    This is the 'analyze, transform, and validate customer data' endpoint.
    """
    record_dict = record.model_dump(exclude_none=True)
    result = validate_customer_data(record_dict, TEMPLATE)
    if not result["valid"]:
        return {"status": "rejected", **result}
    return {"status": "accepted", **result}


@app.post("/record/apply-rules")
def apply_business_rules(record: CustomerRecord):
    """
    Runs the record through all active business rules (XML-defined).
    This is the core 'configure business rules' capability.
    """
    record_dict = record.model_dump(exclude_none=True)
    result = apply_rules(record_dict, RULES)
    return result


@app.get("/rules")
def get_rules():
    """Returns all loaded business rules (for diagnostics/documentation)."""
    return RULES


@app.post("/chat")
def chat(query: ChatQuery):
    """
    AI troubleshooting endpoint. Matches user question against
    the knowledge base using TF-IDF similarity.
    """
    result = ASSISTANT.ask(query.message)
    return result