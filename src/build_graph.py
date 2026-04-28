import networkx as nx

def build_graph(mapped_entities):
    G = nx.DiGraph()

    patient_node = "Patient1"
    G.add_node(patient_node, type="Patient")

    for term, ontology_id, category in mapped_entities:
        G.add_node(term, ontology_id=ontology_id, type=category)

        if category == "conditions":
            G.add_edge(patient_node, term, relation="HAS_CONDITION")
        elif category == "symptoms":
            G.add_edge(patient_node, term, relation="HAS_SYMPTOM")
        elif category == "drugs":
            G.add_edge(patient_node, term, relation="TAKES_DRUG")

    return G

def save_graph(G, path="output/graph.graphml"):
    nx.write_graphml(G, path)