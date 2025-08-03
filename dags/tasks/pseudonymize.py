from faker import Faker
from datetime import datetime

fake = Faker()

def pseudonymize_data(data):
    pseudonymized = []
    for i, item in enumerate(data):
        real_indicator = item.get("indicator", f"missing-{i}")
        pseudo_indicator = f"fake*{i}"
        description = item.get("description", "None")
        masked_description = "*" * len(description) if description else "***"

        pseudonymized.append({
            "otx_id": str(item.get("id")),
            "type": item.get("type", "unknown"),
            "indicator": real_indicator,
            "indicator_pseudo": pseudo_indicator,
            "description": masked_description,
            "created": datetime.now().strftime("%Y-%m-%dT%H:%M:%S")
        })
    return pseudonymized
