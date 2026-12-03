import pytest
from molforge.descriptors import calculate_descriptors

def test_rdkit_optional_or_descriptor():
    try: result = calculate_descriptors("CCO")
    except RuntimeError as exc: assert "RDKit" in str(exc)
    else:
        assert result["molecular_weight"] > 40
        assert result["h_bond_donors"] == 1
