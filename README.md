Clinical Text to Knowledge Graph Pipeline

This project demonstrates a practical pipeline for converting unstructured clinical or biomedical text into structured, ontology-linked knowledge graphs.

Clinical data is often stored as free text, making it difficult to analyse, integrate, and reuse. This pipeline addresses that challenge by extracting key entities, normalising terminology, and mapping concepts to standard ontologies, producing structured graph representations that can support downstream analytics and AI systems.

Key Features
Entity extraction from clinical text
Terminology normalisation to reduce ambiguity
Mapping to standard vocabularies (e.g. SNOMED CT)
Knowledge graph construction using NetworkX
Export to interoperable formats (GraphML, triples)
Motivation

Healthcare and biomedical data suffer from fragmentation, ambiguity, and lack of interoperability. While ontologies and standards exist, integrating them into practical data pipelines remains a challenge.

This project focuses on bridging that gap by providing a transparent, reproducible approach to structuring clinical information.

Future Directions

This prototype can be extended toward:

Integration with FHIR-based systems
Real-time processing of clinical notes
Deployment as an API for structured data extraction
Integration with graph databases (e.g. Neo4j)
Application to genomics and phenotype data integration


![Architecture](docs/architecture.png)


Problem

Clinical data is messy, ambiguous, and hard to integrate.

Solution

A pipeline that:

- Extracts entities
- Maps to ontologies
- Builds structured knowledge graph

Why it matters

-Better interoperability
- Supports AI reliability
- Reduces ambiguity in healthcare systems

Future work: 
- integration with Neo4j / FHIR / real EHR datasets