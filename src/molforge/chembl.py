import requests

BASE = "https://www.ebi.ac.uk/chembl/api/data"

def search_molecules(query: str, limit: int = 20) -> list[dict]:
    if not query.strip(): raise ValueError("query cannot be empty")
    response = requests.get(f"{BASE}/molecule/search.json", params={"q": query, "limit": limit}, timeout=30)
    response.raise_for_status()
    results = []
    for item in response.json().get("molecules", []):
        chembl_id = item.get("molecule_chembl_id")
        results.append({"chembl_id": chembl_id, "pref_name": item.get("pref_name"),
            "molecule_type": item.get("molecule_type"), "max_phase": item.get("max_phase"),
            "canonical_smiles": (item.get("molecule_structures") or {}).get("canonical_smiles"),
            "source_url": f"https://www.ebi.ac.uk/chembl/compound_report_card/{chembl_id}/"})
    return results

def get_activities(chembl_id: str, limit: int = 100) -> list[dict]:
    response = requests.get(f"{BASE}/activity.json",
        params={"molecule_chembl_id": chembl_id, "limit": limit, "standard_type__isnull": "false"}, timeout=30)
    response.raise_for_status()
    return [{"activity_id": x.get("activity_id"), "target_chembl_id": x.get("target_chembl_id"),
        "target_name": x.get("target_pref_name"), "assay_type": x.get("assay_type"),
        "standard_type": x.get("standard_type"), "standard_value": x.get("standard_value"),
        "standard_units": x.get("standard_units"), "pchembl_value": x.get("pchembl_value"),
        "document_chembl_id": x.get("document_chembl_id"),
        "source_url": f"https://www.ebi.ac.uk/chembl/activity/{x.get('activity_id')}/"}
        for x in response.json().get("activities", [])]
