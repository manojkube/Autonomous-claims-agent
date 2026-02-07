MANDATORY_FIELDS = [
    ("Policy Information", "Policy Number"),
    ("Incident Information", "Description"),
    ("Asset Details", "Estimated Damage"),
    ("Other Mandatory Fields", "Claim Type"),
    ("Involved_Parties", "Contact Details")
]

# Validates extracted fields and identifies missing mandatory data
def find_missing_fields(data):
    missing = []

    for section, field in MANDATORY_FIELDS:
        value = data.get(section, {}).get(field)

        if value is None or str(value).strip() == "":
            missing.append(field)

    return missing