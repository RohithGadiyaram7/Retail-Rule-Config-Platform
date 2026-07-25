"""
validators.py
Validates label template JSON files against structural rules.
Proves: JSON configuration, structured data validation, diagnosing issues.
"""

import json
import re


def validate_label_template(template: dict) -> dict:
    """
    Validates a label template dict against expected structure.
    Returns a diagnostic report: {"valid": bool, "errors": [...]}
    """
    errors = []

    required_top_level = ["template_id", "template_name", "version", "product_fields", "layout"]
    for field in required_top_level:
        if field not in template:
            errors.append(f"Missing required top-level field: '{field}'")

    if "product_fields" in template:
        for field_name, rules in template["product_fields"].items():
            if rules.get("required") and "type" not in rules:
                errors.append(f"Field '{field_name}' is required but has no type defined")

            if rules.get("type") == "string" and "max_length" in rules:
                if not isinstance(rules["max_length"], int):
                    errors.append(f"Field '{field_name}': max_length must be an integer")

            if "pattern" in rules:
                try:
                    re.compile(rules["pattern"])
                except re.error as e:
                    errors.append(f"Field '{field_name}': invalid regex pattern - {e}")

    if "layout" in template:
        layout = template["layout"]
        for dim in ["width_mm", "height_mm"]:
            if dim in layout and layout[dim] <= 0:
                errors.append(f"Layout '{dim}' must be greater than 0")

    return {
        "valid": len(errors) == 0,
        "errors": errors,
        "template_id": template.get("template_id", "UNKNOWN")
    }


def validate_customer_data(record: dict, template: dict) -> dict:
    """
    Validates a single customer data record against a label template's rules.
    This is the 'analyze, transform, and validate customer data' requirement.
    """
    errors = []
    fields = template.get("product_fields", {})

    for field_name, rules in fields.items():
        value = record.get(field_name)

        if rules.get("required") and value is None:
            errors.append(f"'{field_name}' is required but missing from record")
            continue

        if value is None:
            continue

        if rules.get("type") == "string" and not isinstance(value, str):
            errors.append(f"'{field_name}' should be a string, got {type(value).__name__}")

        if rules.get("type") == "number" and not isinstance(value, (int, float)):
            errors.append(f"'{field_name}' should be a number, got {type(value).__name__}")

        if "max_length" in rules and isinstance(value, str) and len(value) > rules["max_length"]:
            errors.append(f"'{field_name}' exceeds max_length of {rules['max_length']}")

        if "enum" in rules and value not in rules["enum"]:
            errors.append(f"'{field_name}' value '{value}' not in allowed values {rules['enum']}")

        if "pattern" in rules and isinstance(value, str) and not re.match(rules["pattern"], value):
            errors.append(f"'{field_name}' value '{value}' does not match required pattern")

    return {"valid": len(errors) == 0, "errors": errors}


if __name__ == "__main__":
    # Quick manual test - run this file directly to sanity check
    with open("../data/sample_label_template.json") as f:
        template = json.load(f)

    result = validate_label_template(template)
    print("Template validation:", result)

    test_record = {
        "sku": "SKU12345",
        "product_name": "Organic Coffee Beans 500g",
        "price": 12.99,
        "currency": "USD",
        "barcode": "123456789012"
    }
    record_result = validate_customer_data(test_record, template)
    print("Record validation:", record_result)