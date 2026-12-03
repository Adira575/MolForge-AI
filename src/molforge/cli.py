import argparse, json
from pathlib import Path
from .chembl import search_molecules, get_activities

def main():
    parser = argparse.ArgumentParser(prog="molforge")
    sub = parser.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("search"); s.add_argument("query"); s.add_argument("--limit", type=int, default=20)
    m = sub.add_parser("molecule"); m.add_argument("chembl_id"); m.add_argument("--activities", action="store_true"); m.add_argument("--out")
    args = parser.parse_args()
    if args.cmd == "search": result = search_molecules(args.query, args.limit)
    else:
        result = {"chembl_id": args.chembl_id, "source_url": f"https://www.ebi.ac.uk/chembl/compound_report_card/{args.chembl_id}/"}
        if args.activities: result["activities"] = get_activities(args.chembl_id)
    output = json.dumps(result, indent=2)
    if args.cmd == "molecule" and args.out:
        Path(args.out).parent.mkdir(parents=True, exist_ok=True); Path(args.out).write_text(output, encoding="utf-8")
    print(output)
if __name__ == "__main__": main()
