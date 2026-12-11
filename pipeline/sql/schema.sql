CREATE EXTENSION IF NOT EXISTS vector;

CREATE TABLE IF NOT EXISTS dim_company (
    company_id  SERIAL PRIMARY KEY,
    name        TEXT NOT NULL UNIQUE,
    ticker      TEXT NOT NULL UNIQUE,
    sector      TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS dim_year (
    year_id     SERIAL PRIMARY KEY,
    label       TEXT NOT NULL UNIQUE,   -- e.g. FY2024
    end_date    DATE NOT NULL
);

-- One row per company per year, all money in LKR millions.
CREATE TABLE IF NOT EXISTS fact_financials (
    company_id        INT NOT NULL REFERENCES dim_company,
    year_id           INT NOT NULL REFERENCES dim_year,
    revenue           NUMERIC,
    gross_profit      NUMERIC,
    operating_profit  NUMERIC,
    net_profit        NUMERIC,
    total_assets      NUMERIC,
    total_equity      NUMERIC,
    total_debt        NUMERIC,
    cash              NUMERIC,
    eps               NUMERIC,           -- LKR per share
    source_file_id    INT,
    source_page       INT,               -- page where the figures were found
    PRIMARY KEY (company_id, year_id)
);

CREATE TABLE IF NOT EXISTS report_files (
    file_id     SERIAL PRIMARY KEY,
    company_id  INT NOT NULL REFERENCES dim_company,
    year_id     INT NOT NULL REFERENCES dim_year,
    url         TEXT,
    filename    TEXT NOT NULL,
    downloaded_at TIMESTAMPTZ DEFAULT now(),
    UNIQUE (company_id, year_id)
);

-- Text chunks for RAG. 768 dims matches Gemini text-embedding-004.
CREATE TABLE IF NOT EXISTS report_chunks (
    chunk_id    SERIAL PRIMARY KEY,
    file_id     INT NOT NULL REFERENCES report_files,
    page        INT NOT NULL,
    content     TEXT NOT NULL,
    embedding   vector(768)
);

CREATE INDEX IF NOT EXISTS report_chunks_embedding_idx
    ON report_chunks USING hnsw (embedding vector_cosine_ops);
