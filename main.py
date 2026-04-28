from src.extract import extract_entities
from src.normalize import normalize_terms
from src.map_to_ontology import load_mapping, map_to_ontology
from src.build_graph import build_graph, save_graph

def main():
    with open("data/raw/sample_clinical_notes.txt") as f:
        text = f.read()

    entities = extract_entities(text)
    normalized = normalize_terms(entities)

    mapping_df = load_mapping()
    mapped = map_to_ontology(normalized, mapping_df)

    graph = build_graph(mapped)
    save_graph(graph)

    print("Pipeline complete. Graph saved.")

if __name__ == "__main__":
    main()