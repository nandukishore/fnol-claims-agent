def route_claim(fields, missing_fields):
    description = fields.get("description", "").lower()
    damage = fields.get("estimated_damage", 0)

    if missing_fields:
        return "Manual Review", "Mandatory fields are missing"

    if "fraud" in description or "staged" in description:
        return "Investigation", "Suspicious keywords detected"

    if "injury" in description:
        return "Specialist Queue", "Injury-related claim"

    if damage and damage < 25000:
        return "Fast-track", "Estimated damage below threshold"

    return "Standard Processing", "Normal claim conditions"
