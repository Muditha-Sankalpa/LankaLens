import json
import os
from pathlib import Path

import psycopg
from dotenv import load_dotenv

load_dotenv()  # finds .env by walking up from this file's folder

COMPANIES_FILE = Path(__file__).parent / "companies.json"

INSERT_SQL = """
INSERT INTO dim_company (name, ticker, sector)
VALUES (%(name)s, %(ticker)s, %(sector)s)
ON CONFLICT DO NOTHING
"""


def main() -> None:
    companies = json.loads(COMPANIES_FILE.read_text(encoding="utf-8"))

    inserted = 0
    with psycopg.connect(os.environ["DATABASE_URL"]) as conn:
        with conn.cursor() as cur:
            for company in companies:
                cur.execute(INSERT_SQL, company)
                inserted += cur.rowcount  # 1 if inserted, 0 if skipped

    # leaving the outer `with` commits the transaction
    print(f"Inserted {inserted} of {len(companies)} companies")


if __name__ == "__main__":
    main()