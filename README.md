# ConfigStudio

A Label Template & Business Rule Configuration Platform with an AI Troubleshooting Assistant.

## Overview
ConfigStudio lets you configure product label templates (JSON), define business
rules (XML), validate incoming customer data against both, and get instant
troubleshooting help from an AI assistant when something goes wrong.

## Architecture

configstudio/
├── backend/ FastAPI REST API (Python)
│ ├── main.py API routes
│ ├── validators.py JSON template + record validation
│ ├── rules_engine.py XML business rule parsing + evaluation
│ └── ai_assistant.py TF-IDF based troubleshooting chatbot
├── frontend/ Plain HTML/CSS/JS UI
├── data/ JSON template, XML rules, chatbot knowledge base
└── docs/ Documentation

## Tech Stack
- **Backend:** Python, FastAPI, scikit-learn, lxml
- **Frontend:** HTML, CSS, JavaScript (vanilla, no build step)
- **Data formats:** JSON (label templates), XML (business rules)
- **AI:** TF-IDF + cosine similarity for troubleshooting Q&A

## Core Features
1. **Label Template Validation** — validates JSON template structure (required fields, types, regex patterns, enums)
2. **Business Rule Engine** — parses XML rules and evaluates them against customer records (discounts, expiry flags, currency checks)
3. **Customer Data Validation** — validates incoming records against template + rule constraints, with detailed error reporting
4. **AI Troubleshooting Assistant** — answers configuration/debugging questions using similarity matching against a knowledge base

## API Endpoints
| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/template` | Fetch current label template |
| GET | `/template/validate` | Validate template structure |
| POST | `/record/validate` | Validate a customer record |
| POST | `/record/apply-rules` | Run record through business rules |
| GET | `/rules` | List all loaded business rules |
| POST | `/chat` | Ask the AI troubleshooting assistant |

## Running Locally
```bash
cd backend
pip install -r requirements.txt
python -m uvicorn main:app --reload
```
Then open `frontend/index.html` in a browser.

