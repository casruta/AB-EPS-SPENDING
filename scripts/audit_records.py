"""Check retained observations against the study's original source manifests."""
import csv
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "docs/tools"))
from check_sources import check

DATA = ROOT / "data"
META = DATA / "metadata"


def require(condition, detail):
    if not condition:
        raise ValueError(detail)


def audit(full):
    for register in ["sources.csv"] + (["downloaded_sources.csv"] if full else []):
        errors = check(DATA / register)
        require(not errors, "\n".join(errors))

    for line in (META / "spending/extract_checksums.sha256").read_text().splitlines():
        digest, name = line.split()
        require(hashlib.sha256((ROOT / name).read_bytes()).hexdigest() == digest, name)
    with (META / "spending/eps_manifest.csv").open() as stream:
        issuers = list(csv.DictReader(stream))
    sources = {r["source_id"]: r for r in issuers}
    require(len(sources) == len(issuers), "Duplicate EPS source ID")
    with (DATA / "raw/spending/eps_fiscal_cells.csv").open() as stream:
        for row in csv.DictReader(stream):
            source = sources[row["source_id"]]
            require(source["source_url"].startswith("https://") and source["title_locator"]
                    and row["page_or_section"] and len(source["sha256"]) == 64, row)
    for entry in json.loads((META / "crime/source_archives.json").read_text()):
        path = DATA / "raw/crime" / entry["filename"].replace("_extract.csv.gz", "_table_metadata.csv")
        require(hashlib.sha256(path.read_bytes()).hexdigest() == entry["table_metadata_sha256"], path)
    print("Verified source registers, fiscal extracts, EPS locators and crime metadata.")


if __name__ == "__main__":
    audit("--full" in sys.argv)
