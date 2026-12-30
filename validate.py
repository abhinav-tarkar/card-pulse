"""Checks the CSV files before they are published: columns, types, ranges, dates, sources, and that the page matches.
Run: python validate.py   (Python 3 standard library only; exits 1 on any problem)

as_of is the last day of the period a row describes. It is not the day the figure was published or copied."""
import calendar, csv, datetime, pathlib, re, sys

HERE = pathlib.Path(__file__).resolve().parent
MONTH = re.compile(r"^\d{4}-(0[1-9]|1[0-2])$")
problems = []


def month_end(month):
    year, m = map(int, month.split("-"))
    return datetime.date(year, m, calendar.monthrange(year, m)[1])


def number(low, high):
    def check(value):
        if not re.fullmatch(r"-?\d+(\.\d+)?", value):
            return "is not a plain number"
        return None if low <= float(value) <= high else f"is outside {low} to {high}"
    return check


def text(value):
    return None if value and value == value.strip() else "is empty or has stray spaces"


def url(value):
    return None if re.fullmatch(r"https://[^\s/]+\.[^\s]+", value) else "is not an https link"


def month(value):
    return None if MONTH.match(value) else "is not YYYY-MM"


def date(value):
    try:
        day = datetime.date.fromisoformat(value)
    except ValueError:
        return "is not a YYYY-MM-DD date"
    return None if day <= datetime.date.today() else "is in the future"


def load(name, schema, key):
    """Returns the rows, after checking that the columns match the schema exactly and every value passes its check."""
    before = len(problems)
    with open(HERE / name, encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f, strict=True)
        rows = list(reader)
    if reader.fieldnames != list(schema):
        problems.append(f"{name}: columns are {reader.fieldnames}, expected {list(schema)}")
        return []
    if not rows:
        problems.append(f"{name}: no rows")
    for line, row in enumerate(rows, start=2):
        if None in row or None in row.values():
            problems.append(f"{name} row {line}: wrong number of values")
            continue
        for column, check in schema.items():
            error = check(row[column])
            if error:
                problems.append(f"{name} row {line}: {column} '{row[column]}' {error}")
    keys = [tuple(r[k] for k in key) for r in rows]
    if len(keys) != len(set(keys)):
        problems.append(f"{name}: duplicate {' + '.join(key)}")
    return rows if len(problems) == before else []


def page_date(expected):
    """The date on the page must be the newest as_of in the data."""
    found = re.search(r'<time id="as-of" datetime="([^"]+)">([^<]+)</time>', (HERE / "index.html").read_text(encoding="utf-8"))
    label = f"{expected.day} {expected:%B %Y}"
    if not found or found.groups() != (expected.isoformat(), label):
        problems.append(f"index.html: the as-of date should be {expected.isoformat()} ({label})")


def as_of_matches(name, rows):
    for r in rows:
        if r["as_of"] != month_end(r["month"]).isoformat():
            problems.append(f"{name}: as_of {r['as_of']} is not the last day of {r['month']}")


SOURCES = {"source": text, "source_url": url, "as_of": date}
monthly = load("data.csv", {"month": month, "cards_outstanding_mn": number(50, 400), "spend_inr_lakh_cr": number(0.5, 10), **SOURCES}, ["month"])
issuers = load("issuers.csv", {"month": month, "issuer": text, "spend_inr_cr": number(100, 500000), "cards_outstanding_mn": number(0.1, 100), **SOURCES}, ["month", "issuer"])
april = load("issuers_apr2026.csv", {"issuer": text, "spend_inr_cr": number(100, 500000), "cards_outstanding_mn": number(0.1, 100), "spend_yoy_pct": number(-100, 500), **SOURCES}, ["issuer"])

if monthly:
    as_of_matches("data.csv", monthly)
    for a, b in zip(monthly, monthly[1:]):
        if month_end(a["month"]) + datetime.timedelta(days=1) != datetime.date.fromisoformat(b["month"] + "-01"):
            problems.append(f"data.csv: {b['month']} does not directly follow {a['month']}")
    latest = month_end(monthly[-1]["month"])
    page_date(latest)
    page = (HERE / "index.html").read_text(encoding="utf-8")
    for name, column in (("cards", "cards_outstanding_mn"), ("spend", "spend_inr_lakh_cr")):
        found = re.search(rf"var {name}=\[([^\]]+)\]", page)
        if not found or [float(v) for v in found[1].split(",")] != [float(r[column]) for r in monthly]:
            problems.append(f"index.html: the '{name}' chart values do not match {column} in data.csv")
if issuers:
    as_of_matches("issuers.csv", issuers)
if issuers and april:
    trend = {r["issuer"]: (r["spend_inr_cr"], r["cards_outstanding_mn"]) for r in issuers if r["month"] == "2026-04"}
    for r in april:
        if trend.get(r["issuer"]) != (r["spend_inr_cr"], r["cards_outstanding_mn"]):
            problems.append(f"issuers_apr2026.csv: {r['issuer']} differs from issuers.csv for 2026-04")
        if r["as_of"] != "2026-04-30":
            problems.append(f"issuers_apr2026.csv: {r['issuer']} as_of should be 2026-04-30")

for p in problems:
    print("FAIL ", p)
print("Problems found." if problems else f"All data checks passed. Data as of {latest}.")
sys.exit(bool(problems))
