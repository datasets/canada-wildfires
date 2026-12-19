"""Download the Canadian National Fire Database summary statistics into archive/.
    python3 scripts/fetch.py        (standard library only)

Natural Resources Canada publishes yearly fire counts and area burned, derived from the Canadian
National Fire Database (CNFDB) point data, as one workbook in the CWFIS downloads folder. It is
refreshed after each fire season. Writes archive/NFDB_point_stats.xlsx (as downloaded) and
archive/sources.json (URL, bytes, sha256, date, Last-Modified). Requests carry an identified
User-Agent with a project contact; no personal details.
"""
import datetime, hashlib, json, pathlib, time, urllib.request

ARCHIVE = pathlib.Path(__file__).resolve().parent.parent / "archive"
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
URL = "https://cwfis.cfs.nrcan.gc.ca/downloads/nfdb/fire_pnt/current_version/NFDB_point_stats.xlsx"

for attempt in range(1, 6):
    try:
        with urllib.request.urlopen(urllib.request.Request(URL, headers={"User-Agent": UA}), timeout=120) as r:
            body, modified = r.read(), r.headers.get("Last-Modified")
        break
    except Exception as e:  # noqa: BLE001 - retry network errors, then fail loudly
        if attempt == 5:
            raise SystemExit(f"fetch: {URL}: {e}")
        time.sleep(10 * attempt)
if not body.startswith(b"PK"):
    raise SystemExit("fetch: the download is not an xlsx workbook")
(ARCHIVE / "NFDB_point_stats.xlsx").write_bytes(body)
meta = {"retrieved": datetime.date.today().isoformat(), "userAgent": UA,
        "files": [{"name": "NFDB_point_stats.xlsx", "url": URL, "lastModified": modified,
                   "bytes": len(body), "sha256": hashlib.sha256(body).hexdigest()}]}
(ARCHIVE / "sources.json").write_text(json.dumps(meta, indent=2) + "\n")
print(f"{URL}: {len(body)} bytes, last modified {modified}")
