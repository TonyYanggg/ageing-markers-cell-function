"""Build a title screening queue from the most recent complete archive per query."""
import csv
from collections import defaultdict
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def read_records(path, raw):
    if path.suffix == ".json":
        for r in json.loads(raw)["resultList"]["result"]:
            yield r.get("pmid", ""), r.get("doi", ""), r.get("title", ""), r["source"] + ":" + r["id"]
    else:
        for block in raw.decode("utf-8").strip().split("\n\n"):
            fields = {}
            tag = ""
            for line in block.splitlines():
                if line[:6].strip().endswith("-"):
                    tag = line[:4].strip()
                    fields.setdefault(tag, []).append(line[6:].strip())
                elif line.startswith("      ") and tag:
                    fields[tag][-1] += " " + line.strip()
            if "PMID" in fields:
                doi = next((x[:-6] for x in fields.get("AID", []) + fields.get("LID", [])
                            if x.endswith(" [doi]")), "")
                yield fields["PMID"][0], doi, fields.get("TI", [""])[0], ""


def main():
    records = {}
    complete = {}
    for path in sorted((ROOT / "data/raw").glob("*/*/manifest.json")):
        complete[path.parent.parent.name] = path
    if not complete:
        raise SystemExit("No verified database archive available")
    for key, path in complete.items():
        manifest = json.loads(path.read_text(encoding="utf-8"))
        for name, digest in manifest["sha256"].items():
            raw = (path.parent / name).read_bytes()
            if hashlib.sha256(raw).hexdigest() != digest:
                raise ValueError(f"Checksum mismatch: {name}")
            if name.startswith("search") and name.endswith(".json"):
                continue
            for pmid, doi, title, fallback in read_records(Path(name), raw.replace(b"\r\n", b"\n")):
                identity = "PMID:" + pmid if pmid else "DOI:" + doi.lower() if doi else fallback
                row = records.setdefault(identity, [pmid, doi, title, set()])
                if not row[1] and doi:
                    row[1] = doi
                row[3].add(key)
    out = ROOT / "results/database-title-queue.csv"
    with out.open("w", newline="", encoding="utf-8-sig") as stream:
        writer = csv.writer(stream)
        writer.writerow(["record_id", "pmid", "doi", "title", "search_ids"])
        for identity, (pmid, doi, title, keys) in sorted(records.items()):
            writer.writerow([identity, pmid, doi, title, ";".join(sorted(keys))])
    by_doi = defaultdict(list)
    for identity, (_, doi, title, _) in records.items():
        if doi:
            by_doi[doi.strip().lower()].append((identity, title))
    with (out.parent / "duplicate-review.csv").open("w", newline="", encoding="utf-8-sig") as stream:
        writer = csv.writer(stream)
        writer.writerow(["shared_doi", "record_id", "title"])
        for doi, entries in sorted(by_doi.items()):
            if len(entries) > 1:
                writer.writerows((doi, identity, title) for identity, title in entries)
    print(len(records), "title records across", ", ".join(sorted(complete)))


if __name__ == "__main__":
    main()
