import spacy

nlp = spacy.load("en_core_web_sm")

def extract_entities(text):
    doc = nlp(text)
    
    symptoms = []
    conditions = []
    drugs = []

    # very simple keyword-based approach (expand later)
    symptom_keywords = ["pain", "breath"]
    condition_keywords = ["diabetes", "hypertension"]
    drug_keywords = ["metformin", "aspirin"]

    for token in doc:
        if token.text.lower() in symptom_keywords:
            symptoms.append(token.text.lower())
        if token.text.lower() in condition_keywords:
            conditions.append(token.text.lower())
        if token.text.lower() in drug_keywords:
            drugs.append(token.text.lower())

    return {
        "symptoms": list(set(symptoms)),
        "conditions": list(set(conditions)),
        "drugs": list(set(drugs)),
    }