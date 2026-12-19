"""Build data/*.csv from archive/NFDB_point_stats.xlsx.
    pip install openpyxl && python3 scripts/build.py

Reads three English sheets of the CNFDB summary workbook: national totals per year
(NFDB_Summary_Stats), the same by agency (NFDB_Summary_Stats_By_Agency: provinces, territories and
Parks Canada) and by cause (NFDB_Cause_Stats). Average rows at the foot of each sheet are skipped.
Hectares are rounded to whole hectares. Stops if a sheet or column header has moved.
"""
import csv, pathlib
import openpyxl

ROOT = pathlib.Path(__file__).resolve().parent.parent
wb = openpyxl.load_workbook(ROOT / "archive" / "NFDB_point_stats.xlsx", read_only=True, data_only=True)
AGENCIES = {"AB": "Alberta", "BC": "British Columbia", "MB": "Manitoba", "NB": "New Brunswick",
            "NL": "Newfoundland and Labrador", "NS": "Nova Scotia", "NT": "Northwest Territories",
            "NU": "Nunavut", "ON": "Ontario", "PEI": "Prince Edward Island", "PC": "Parks Canada",
            "QC": "Quebec", "SK": "Saskatchewan", "YT": "Yukon"}


def sheet(name):
    if name not in wb.sheetnames:
        raise SystemExit(f"build: sheet {name} is missing")
    return list(wb[name].iter_rows(values_only=True))


def expect(row, want):
    got = tuple(row[: len(want)])
    if got != tuple(want):
        raise SystemExit(f"build: header changed: {got} != {tuple(want)}")


def ha(v):
    return "" if v in (None, "") else round(float(v))


def n(v):
    return "" if v in (None, "") else int(v)


def years(rows, start):
    for r in rows[start:]:
        if isinstance(r[0], int):
            yield r
        elif r[0] is not None and "average" not in str(r[0]).lower() and str(r[0]) not in ("Grand Total", "Average"):
            raise SystemExit(f"build: unexpected row {r[:3]}")


def write(path, header, rows):
    rows = sorted(rows, key=lambda r: tuple(r[:2]))
    with open(ROOT / "data" / path, "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)
    print(f"data/{path}: {len(rows)} rows")


# National totals
s = sheet("NFDB_Summary_Stats")
expect(s[5], ["YEAR", "FIRES", "TOTAL_HA", "MAX_SIZE_HA", "FIRES >200ha", "TOTAL_HA (>200ha)", "TOTAL HA (ADJUSTED_HA)"])
write("canada-wildfires.csv",
      ["year", "fires", "hectares", "largest_fire_hectares", "large_fires", "large_fire_hectares", "nbac_hectares"],
      [[r[0], n(r[1]), ha(r[2]), ha(r[3]), n(r[4]), ha(r[5]), ha(r[6])] for r in years(s, 6)])

# By agency: a block of columns per agency, named in row 4 with column names in row 6
s = sheet("NFDB_Summary_Stats_By_Agency")
expect(s[5], ["YEAR", "FIRES", "TOTAL_HA"])
starts = [(j, v) for j, v in enumerate(s[3]) if v]
out = []
for k, (j, code) in enumerate(starts):
    if code == "CANADA":
        continue
    if code not in AGENCIES:
        raise SystemExit(f"build: unknown agency {code}")
    end = starts[k + 1][0] if k + 1 < len(starts) else len(s[5])
    cols = {s[5][i]: i for i in range(j, end) if s[5][i]}
    for r in years(s, 6):
        get = lambda c: r[cols[c]] if c in cols else None
        if get("FIRES") in (None, "") and get("ADJUSTED HA") in (None, ""):
            continue
        out.append([r[0], code, AGENCIES[code], n(get("FIRES")), ha(get("TOTAL_HA")), ha(get("MAX_SIZE_HA")), ha(get("ADJUSTED HA"))])
write("by-agency.csv", ["year", "agency_code", "agency", "fires", "hectares", "largest_fire_hectares", "nbac_hectares"], out)

# By cause
s = sheet("NFDB_Cause_Stats")
expect(s[2], [None, "HUMAN CAUSED FIRES", None, None, None, "NATURE CAUSED FIRES", None, None, None, "UNDETERMINED CAUSED FIRES"])
expect(s[3], ["YEAR", "FIRES", "% FIRES", "HECTARES BURNED", "% HA", "FIRES", "% FIRES", "HECTARES BURNED", "% HA", "FIRES", "% FIRES", "HECTARES BURNED"])
write("by-cause.csv",
      ["year", "human_fires", "human_hectares", "natural_fires", "natural_hectares", "undetermined_fires", "undetermined_hectares"],
      [[r[0], n(r[1]), ha(r[3]), n(r[5]), ha(r[7]), n(r[9]), ha(r[11])] for r in years(s, 4)])
