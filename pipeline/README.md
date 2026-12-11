# Pipeline

Steps (run in order):

1. `01_catalog.py` – list the ~50 reports (company, year, URL) into `data/catalog.csv`
2. `02_download.py` – download PDFs into `data/raw/`
3. `03_extract.py` – pull key figures with pdfplumber/Camelot into `data/extracted/`
4. `04_load.py` – load into PostgreSQL
5. `05_validate.py` – data-quality checks (assets = liabilities + equity, no negative revenue)

Ticker symbols in `companies.json` are best guesses: verify them against the CSE site.
Stubs are not written yet; start with the 3 cleanest reports.
