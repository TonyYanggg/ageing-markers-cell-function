"""Archive exact searches, with a manifest only after all records are counted."""
import csv
import hashlib
import json
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[1]
EPMC = "https://www.ebi.ac.uk/europepmc/webservices/rest/search"
NCBI = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"


def fetch(url, params):
    with urlopen(url + "?" + urlencode(params), timeout=60) as response:
        return response.read()


def archive(row):
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
    folder = ROOT / "data" / "raw" / row["search_id"] / stamp
    folder.mkdir(parents=True)
    query = row["search_query"]
    files = {}

    def save(name, raw):
        (folder / name).write_bytes(raw)
        files[name] = hashlib.sha256(raw).hexdigest()

    seen = set()
    if row["source"] == "Europe PMC":
        cursor = "*"
        page = 0
        while True:
            raw = fetch(EPMC, dict(query=query, format="json", pageSize=500,
                                   cursorMark=cursor, resultType="lite"))
            data = json.loads(raw)
            if page == 0:
                count = data["hitCount"]
            page += 1
            save(f"page-{page:04}.json", raw)
            records = data["resultList"]["result"]
            seen.update((r["source"], r["id"]) for r in records)
            if len(seen) >= count:
                break
            nxt = data.get("nextCursorMark")
            if not records or not nxt or nxt == cursor:
                raise ValueError("Incomplete cursor export")
            cursor = nxt
    else:
        raw = fetch(NCBI + "esearch.fcgi", dict(db="pubmed", term=query,
                    retmode="json", retmax=0, usehistory="y"))
        save("search.json", raw)
        result = json.loads(raw)["esearchresult"]
        count = int(result["count"])
        subsets = [result]
        if count > 9999:
            subsets = []
            spans = [(1, 999999999)]
            while spans:
                lo, hi = spans.pop()
                time.sleep(0.4)
                term = f"({query}) AND {lo}:{hi}[uid]"
                raw = fetch(NCBI + "esearch.fcgi", dict(db="pubmed", term=term,
                            retmode="json", retmax=0, usehistory="y"))
                save(f"search-{lo}-{hi}.json", raw)
                subset = json.loads(raw)["esearchresult"]
                if int(subset["count"]) > 9999:
                    mid = (lo + hi) // 2
                    spans.extend([(lo, mid), (mid + 1, hi)])
                elif int(subset["count"]):
                    subsets.append(subset)
        for part, subset in enumerate(subsets):
            for start in range(0, int(subset["count"]), 500):
                time.sleep(0.4)
                raw = fetch(NCBI + "efetch.fcgi", dict(db="pubmed", WebEnv=subset["webenv"],
                            query_key=subset["querykey"], retstart=start, retmax=500,
                            rettype="medline", retmode="text"))
                save(f"records-{part}-{start:06}.nbib", raw)
                seen.update(line[6:].strip() for line in raw.splitlines() if line.startswith(b"PMID- "))
    if len(seen) != count:
        raise ValueError(f"Expected {count} distinct records, received {len(seen)}")
    manifest = dict(search_id=row["search_id"], source=row["source"], query=query,
                    retrieved_utc=stamp, count=count, sha256=files)
    (folder / "manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    print(row["search_id"], count, folder, flush=True)


if __name__ == "__main__":
    with (ROOT / "data/searches.csv").open(encoding="utf-8-sig", newline="") as handle:
        queries = {r["search_id"]: r for r in csv.DictReader(handle)
                   if r["source"] in {"Europe PMC", "PubMed"}}
    for key in sys.argv[1:] or queries:
        archive(queries[key])
