"""Export the query log of the lab_data SQL endpoint to results/sql-endpoint-query-log.csv.

The source tests (finding 13) read lab_data through its SQL endpoint. queryinsights.exec_requests_history
keeps about 30 days, so this export is the lasting record of which steps folded into SQL.

Each statement is tied to the harness run whose refresh window (plus 30 s) contains its start time,
using results/harness-runs.csv. login_name is left out, and e-mail addresses in the statement text
(Fabric logs the submitter in sp_set_session_context) are replaced with <user>.

Run from the repo root:  python analysis/export-sql-query-log.py
Needs the signed-in az CLI user, pyodbc and ODBC Driver 17 or 18 for SQL Server.
"""
import csv
import datetime as dt
import json
import re
import struct
import subprocess

import pyodbc

HOST = "<lakehouse-sql-endpoint-host>"
DATABASE = "lab_data"
OUT = "results/sql-endpoint-query-log.csv"
EMAIL = re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+")


def connect():
    token = json.loads(subprocess.run("az account get-access-token --resource https://database.windows.net/ -o json",
                                      shell=True, capture_output=True, text=True, check=True).stdout)["accessToken"]
    raw = token.encode("utf-16-le")
    driver = next(d for d in ("ODBC Driver 18 for SQL Server", "ODBC Driver 17 for SQL Server") if d in pyodbc.drivers())
    return pyodbc.connect(f"Driver={{{driver}}};Server={HOST},1433;Database={DATABASE};Encrypt=yes;TrustServerCertificate=no",
                          attrs_before={1256: struct.pack(f"<I{len(raw)}s", len(raw), raw)}, timeout=60)


def parse(ts):
    return dt.datetime.fromisoformat(ts.rstrip("Z")[:26])


def main():
    cur = connect().cursor()
    cur.execute("SELECT * FROM queryinsights.exec_requests_history ORDER BY start_time")
    cols = [d[0] for d in cur.description]
    rows = cur.fetchall()
    runs = [(parse(r["refresh_start_utc"]), parse(r["refresh_end_utc"]), r)
            for r in csv.DictReader(open("results/harness-runs.csv", encoding="utf-8"))
            if (r.get("source_type_readback") or "") == "sql" and r["refresh_start_utc"] and r["refresh_end_utc"]]
    keep = [c for c in cols if c != "login_name"]
    margin = dt.timedelta(seconds=30)
    tagged = 0
    with open(OUT, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["harness_run_id", "variant", "capacity", "data_tag"] + keep)
        for row in rows:
            d = dict(zip(cols, row))
            hits = [r for a, b, r in runs if a - margin <= d["start_time"] <= b + margin]
            r = hits[0] if len(hits) == 1 else None
            tagged += r is not None
            run = [r["harness_run_id"], r["variant"], r["capacity"], r["data_tag"]] if r else ["ambiguous" if hits else "", "", "", ""]
            w.writerow(run + [EMAIL.sub("<user>", "" if d[k] is None else str(d[k]).replace("\r\n", "\n")) for k in keep])
    print(f"{len(rows)} statements, {tagged} tied to one SQL-source run, written to {OUT}")


if __name__ == "__main__":
    main()
