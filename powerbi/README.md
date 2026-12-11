# Power BI

Put `LankaLens.pbix` and screenshots here. Star schema: `fact_financials`, `dim_company`, `dim_year`
(see `pipeline/sql/schema.sql`). Fallback if the Supabase connection fails: CSV exports from the pipeline.

DAX measures: Net Profit Margin, Return on Equity, Debt to Equity, Revenue Growth YoY, 5-Year CAGR.
