"""Member 4: run the SQL reports and save the results as one report."""
import sys
import mysql.connector
from common import ROOT, REPORTS

sys.path.insert(0, str(ROOT / "config"))
from db_config import DB  # noqa: E402

con = mysql.connector.connect(**DB)
cur = con.cursor()
out, title = ["# Business Intelligence Report", ""], None
statement = ""
for line in (ROOT / "sql" / "03_business_reports.sql").read_text().splitlines():
    if line.startswith("--"):
        title = line[2:].strip()
        continue
    statement += line + "\n"
    if line.rstrip().endswith(";"):
        cur.execute(statement)
        if cur.with_rows:
            rows = cur.fetchall()
            out += [f"## {title}", f"{len(rows)} rows" + (" (first 40 shown)" if len(rows) > 40 else ""), "",
                    "| " + " | ".join(d[0] for d in cur.description) + " |",
                    "|" + "---|" * len(cur.description)]
            out += ["| " + " | ".join(str(v) for v in r) + " |" for r in rows[:40]] + [""]
        statement = ""
REPORTS.mkdir(exist_ok=True)
(REPORTS / "04_business_report.md").write_text("\n".join(out), encoding="utf-8")
con.commit()
con.close()
print("Business report created")
