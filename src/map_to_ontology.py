import pandas as pd

def load_mapping(path="data/mappings/ontology_map.csv"):
    return pd.read_csv(path)

def map_to_ontology(normalized_entities, mapping_df):
    mapped = []

    for category, items in normalized_entities.items():
        for item in items:
            match = mapping_df[mapping_df["term"].str.lower() == item.lower()]
            if not match.empty:
                ontology_id = match.iloc[0]["ontology_id"]
                mapped.append((item, ontology_id, category))
            else:
                mapped.append((item, "UNKNOWN", category))

    return mapped