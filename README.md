# Global Startup Explorer

Interactive dashboard of 222 researched startups (agri-first, 32 countries) plus 13 historical/closed cases.

- `index.html` + `startups.json` — the dashboard (keep them side by side)
- `Global_Startup_Database.xlsx` — Excel master database
- `images/` — startup photos named `<startup-slug>.jpg`, optional `captions.json`
- `source/` — build script, template and data files (`python3 build.py` after `pip install openpyxl`)

Relevance score is for agri-startup relevance, not investment attractiveness. V1 = source-checked 2025-26; V2 = real company, status not re-checked.
