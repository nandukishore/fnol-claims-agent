import sys
import json
from extractor import extract_text_from_pdf
from utils import extract_fields, find_missing_fields
from router import route_claim

MANDATORY_FIELDS = [
    "policy_number",
    "date_of_loss",
    "description",
    "estimated_damage"
]

def main(pdf_path):
    text = extract_text_from_pdf(pdf_path)
    fields = extract_fields(text)
    missing = find_missing_fields(fields, MANDATORY_FIELDS)

    route, reason = route_claim(fields, missing)

    output = {
        "extractedFields": fields,
        "missingFields": missing,
        "recommendedRoute": route,
        "reasoning": reason
    }

    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python main.py <fnol_pdf>")
    else:
        main(sys.argv[1])
