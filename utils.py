import re

def extract_fields(text):
    fields = {}

    # Policy Number (ACORD appears multiple times)
    policy_match = re.search(r"POLICY NUMBER\s+([A-Z0-9\-]+)", text, re.IGNORECASE)
    if policy_match:
        fields["policy_number"] = policy_match.group(1)

    # Date of Loss
    date_match = re.search(r"DATE OF LOSS\s+AND TIME\s+(AM|PM)?\s*([0-9/]+)", text, re.IGNORECASE)
    if date_match:
        fields["date_of_loss"] = date_match.group(2)

    # Estimated Damage
    damage_match = re.search(r"ESTIMATE AMOUNT[:\s]+\$?([0-9,]+)", text, re.IGNORECASE)
    if damage_match:
        fields["estimated_damage"] = int(damage_match.group(1).replace(",", ""))

    # Description (take first meaningful block)
    desc_match = re.search(r"DESCRIPTION OF ACCIDENT(.+?)(LOCATION|LOSS|VEHICLE)", text, re.IGNORECASE | re.DOTALL)
    if desc_match:
        fields["description"] = desc_match.group(1).strip()

    return fields


def find_missing_fields(fields, mandatory_fields):
    return [f for f in mandatory_fields if f not in fields]
