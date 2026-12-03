# MolForge-AI
**Evidence-linked computational drug discovery and molecular design**

MolForge-AI is a research software MVP for searching ChEMBL, retrieving public bioactivity records and calculating molecular descriptors with RDKit. It is not a clinical decision system and does not predict clinical efficacy.

## MVP
- Search ChEMBL by compound name or identifier.
- Retrieve assay-linked activity records.
- Calculate descriptors from SMILES using RDKit.
- Export JSON/CSV-ready records with source links.
- Keep measured assay data separate from computed descriptors.

## Install
```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[chem,dev]"
molforge search "imatinib" --limit 10
molforge molecule CHEMBL941 --activities --out outputs/imatinib.json
pytest
```

## Provenance
Primary source: ChEMBL https://www.ebi.ac.uk/chembl/. Retain ChEMBL identifiers and source URLs. Activity values are assay-context dependent: check assay type, target confidence, organism, units and publication before comparing values.

## Roadmap
PubChem and PDB cross-references; protein structure viewer and docking adapters; ADMET evidence panel; reproducible virtual-screening benchmarks and decoy controls.

A docking score, descriptor or database activity record is not proof of binding, selectivity, safety or therapeutic benefit. Computational results require experimental validation. Do not rank candidates across incompatible assay conditions.
