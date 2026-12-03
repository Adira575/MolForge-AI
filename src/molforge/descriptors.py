def calculate_descriptors(smiles: str) -> dict:
    try:
        from rdkit import Chem
        from rdkit.Chem import Descriptors, Crippen, rdMolDescriptors
    except ImportError as exc:
        raise RuntimeError("Install RDKit with: pip install -e '.[chem]'") from exc
    molecule = Chem.MolFromSmiles(smiles)
    if molecule is None: raise ValueError("SMILES could not be parsed by RDKit")
    return {"canonical_smiles": Chem.MolToSmiles(molecule),
        "molecular_weight": Descriptors.MolWt(molecule), "logp": Crippen.MolLogP(molecule),
        "tpsa": rdMolDescriptors.CalcTPSA(molecule), "h_bond_donors": rdMolDescriptors.CalcNumHBD(molecule),
        "h_bond_acceptors": rdMolDescriptors.CalcNumHBA(molecule),
        "rotatable_bonds": rdMolDescriptors.CalcNumRotatableBonds(molecule)}
