# LankaLens

AI analyst for 10 Colombo Stock Exchange companies. Every figure comes from a tested
Python tool and cites the annual-report page it came from. The LLM never does the maths.

> Not investment advice. Data comes from public annual reports published on the CSE website.

## Layout

| Folder | Purpose |
|---|---|
| `pipeline/` | Download, parse and load annual reports into PostgreSQL |
| `backend/` | FastAPI API, financial tools, RAG search, Gemini agent |
| `mcp_server/` | MCP server exposing the financial tools |
| `frontend/` | Next.js chat app, comparison pages |
| `powerbi/` | `.pbix` dashboard, Power Query and DAX notes |
| `evaluation/` | 40-question evaluation set and runner |
| `docs/` | Architecture diagram, notes |
| `data/` | Raw PDFs and extracted CSVs (git-ignored) |

## Quick start

```powershell
Copy-Item .env.example .env
docker compose up -d db
cd backend
python -m venv .venv; .\.venv\Scripts\Activate.ps1
pip install -r requirements-dev.txt
pytest
uvicorn app.main:app --reload
```

## Status

See the progress checklist in `LankaLens_Project_Proposal.pdf`.
