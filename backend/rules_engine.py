"""
rules_engine.py
Parses XML business rules and applies them to customer data records.
Proves: XML configuration, business rule logic, root-cause diagnosis.
"""

from lxml import etree


def load_rules(xml_path: str) -> list:
    """Parses the XML rules file into a list of rule dicts."""
    tree = etree.parse(xml_path)
    root = tree.getroot()

    rules = []
    for rule_el in root.findall("rule"):
        condition_el = rule_el.find("condition")
        action_el = rule_el.find("action")
        applies_el = rule_el.find("appliesTo")

        rule = {
            "id": rule_el.get("id"),
            "name": rule_el.get("name"),
            "active": rule_el.get("active") == "true",
            "condition": dict(condition_el.attrib) if condition_el is not None else {},
            "action": dict(action_el.attrib) if action_el is not None else {},
            "appliesTo": dict(applies_el.attrib) if applies_el is not None else {},
        }
        rules.append(rule)

    return rules


def evaluate_condition(record: dict, condition: dict) -> bool:
    """Checks if a record satisfies a single rule's condition."""
    field = condition.get("field")
    operator = condition.get("operator")
    value = condition.get("value")

    record_value = record.get(field)
    if record_value is None:
        return False

    try:
        if operator == "greaterThanOrEqual":
            return float(record_value) >= float(value)
        elif operator == "lessThan":
            return float(record_value) < float(value)
        elif operator == "equals":
            return str(record_value) == str(value)
        elif operator == "notIn":
            allowed = value.split(",")
            return str(record_value) not in allowed
    except (ValueError, TypeError) as e:
        # Diagnostic-friendly error instead of a silent crash
        raise ValueError(f"Condition evaluation failed for field '{field}': {e}")

    return False


def apply_rules(record: dict, rules: list) -> dict:
    """
    Runs all active rules against a record.
    Returns a report of which rules fired and what actions resulted.
    This is the 'investigate and resolve technical issues' piece in action.
    """
    fired_actions = []
    errors = []

    for rule in rules:
        if not rule["active"]:
            continue
        try:
            if evaluate_condition(record, rule["condition"]):
                fired_actions.append({
                    "rule_id": rule["id"],
                    "rule_name": rule["name"],
                    "action": rule["action"]
                })
        except ValueError as e:
            errors.append({"rule_id": rule["id"], "error": str(e)})

    return {"fired_actions": fired_actions, "errors": errors}


if __name__ == "__main__":
    rules = load_rules("../data/sample_business_rules.xml")
    print(f"Loaded {len(rules)} rules")

    test_record = {
        "quantity": 12,
        "daysToExpiry": 5,
        "currency": "GBP"
    }

    result = apply_rules(test_record, rules)
    print("Rules fired:", result["fired_actions"])
    print("Errors:", result["errors"])