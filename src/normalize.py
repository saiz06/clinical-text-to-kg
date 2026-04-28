def normalize_terms(entities):
    mapping = {
        "diabetes": "Type 2 Diabetes Mellitus",
        "hypertension": "Hypertension",
        "metformin": "Metformin",
        "aspirin": "Aspirin"
    }

    normalized = {}

    for category, items in entities.items():
        normalized[category] = [mapping.get(i, i) for i in items]

    return normalized