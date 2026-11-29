"""Build the small starter database that is kept in git (data/seed/epa_seed.db).

The full database (instance/epa_data.db, about 190 MB) is not in git. This copies a slice of it
so a fresh clone has data to run with: every record for the chosen states, the TRACI factors,
and the dataset list. Model runs are left out; setup.bat trains the models from this data.

    venv\\Scripts\\python.exe scripts\\build_seed_db.py            (KY and WV)
    venv\\Scripts\\python.exe scripts\\build_seed_db.py KY OH      (other states)
"""

import sqlite3
import sys
from pathlib import Path

PROJECT = Path(__file__).resolve().parent.parent
SOURCE = PROJECT / "instance" / "epa_data.db"
TARGET = PROJECT / "data" / "seed" / "epa_seed.db"
DEFAULT_STATES = ["KY", "WV"]


def build(states):
    if not SOURCE.exists():
        raise SystemExit(f"Full database not found at {SOURCE}")
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    if TARGET.exists():
        TARGET.unlink()
    con = sqlite3.connect(TARGET)
    con.execute("ATTACH DATABASE ? AS src", (str(SOURCE),))
    # copy the table definitions as they are, so the schema matches the app exactly
    for name, sql in con.execute("SELECT name, sql FROM src.sqlite_master WHERE type='table' AND sql IS NOT NULL"):
        con.execute(sql)
    marks = ",".join("?" * len(states))
    con.execute(f"INSERT INTO facility_records SELECT * FROM src.facility_records WHERE state IN ({marks})", states)
    con.execute("INSERT INTO uploaded_datasets SELECT * FROM src.uploaded_datasets "
                "WHERE id IN (SELECT DISTINCT dataset_id FROM facility_records)")
    con.execute("INSERT INTO traci_factors SELECT * FROM src.traci_factors")
    # row counts on the dataset list should match what is actually in the seed
    con.execute("UPDATE uploaded_datasets SET row_count = "
                "(SELECT COUNT(*) FROM facility_records r WHERE r.dataset_id = uploaded_datasets.id)")
    con.commit()
    con.execute("DETACH DATABASE src")
    con.execute("VACUUM")
    counts = con.execute("SELECT state, COUNT(*) FROM facility_records GROUP BY state").fetchall()
    con.close()
    size = TARGET.stat().st_size / 1e6
    print(f"Wrote {TARGET} ({size:.1f} MB): " + ", ".join(f"{s} {n:,}" for s, n in counts))


if __name__ == "__main__":
    build([s.upper() for s in sys.argv[1:]] or DEFAULT_STATES)
