# Troubleshooting Guide

## Record Rejected During Validation
**Cause:** Missing required field, wrong data type, or value doesn't match pattern/enum.
**Fix:** Check the response `errors` array — each entry names the exact field and rule violated.

## Business Rule Not Firing
**Cause:** Condition field missing from record, or value doesn't meet threshold.
**Fix:** Confirm the field name matches exactly (case-sensitive) and the value type is correct (numbers must be numeric, not strings).

## Currency Rejected
**Cause:** RULE-CURRENCY-01 only allows USD, EUR, INR.
**Fix:** Either correct the record's currency or extend the rule's `notIn` value list in the XML.

## CORS Error in Browser Console
**Cause:** Frontend and backend running on different origins without CORS enabled.
**Fix:** Confirm `CORSMiddleware` is active in `main.py` and the FastAPI server is running.

## AI Assistant Gives Low-Confidence Answer
**Cause:** Question phrasing doesn't overlap enough with knowledge base entries.
**Fix:** Rephrase using terms closer to the rule/field names, or add a new Q&A entry to `knowledge_base.json`.