# -*- coding: utf-8 -*-
"""Rebuild dashboard + Excel.  Add startups by appending E(...) entries to EXTRA in data_core.py, then run:
    python3 build.py
Outputs: Global_Startup_Explorer.html, Global_Startup_Database.xlsx, startups_master.json"""
import json, os, datetime
from collections import Counter
from data_core import build_startups, HIST
from data_content import GLOSSARY, NEXT_BIG, RADAR
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out"); os.makedirs(OUT, exist_ok=True)
data = build_startups()
today = "2026-11-29"
meta = {"batch": 5, "date": today}

IMGDIR = os.path.join(HERE, "images")   # drop photos here named like the startup slug (e.g. halter.jpg), then rebuild
import re as _re
for s in data:
    slug = _re.sub(r"[^a-z0-9]+", "-", s["n"].lower()).strip("-")
    for ext in ("jpg", "jpeg", "png", "webp"):
        if os.path.exists(os.path.join(IMGDIR, f"{slug}.{ext}")):
            s["img"] = f"images/{slug}.{ext}"; break
try: CAPS = json.load(open(os.path.join(IMGDIR, "captions.json"), encoding="utf-8"))   # {slug: {"c": one-line caption, "u": article URL}}
except Exception: CAPS = {}
for s in data:
    if s.get("img"):
        c = CAPS.get(_re.sub(r"[^a-z0-9]+", "-", s["n"].lower()).strip("-"), {})
        if c.get("c"): s["cap"] = c["c"]
        if c.get("u"): s["imgsrc"] = c["u"]
json.dump(data, open(os.path.join(OUT, "startups_master.json"), "w"), indent=1, ensure_ascii=False)

html = open(os.path.join(HERE, "template.html"), encoding="utf-8").read()
def j(x): return json.dumps(x, ensure_ascii=False).replace("</", "<\\/")
html = (html.replace("/*GLOSS*/", j({k: list(v) for k, v in GLOSSARY.items()}))
        .replace("/*NEXT*/", j(NEXT_BIG)).replace("/*RADAR*/", j(RADAR)).replace("/*HIST*/", j(HIST)).replace("/*META*/", j(meta)))
open(os.path.join(OUT, "Global_Startup_Explorer.html"), "w", encoding="utf-8").write(html)
with open(os.path.join(OUT, "startups.json"), "w", encoding="utf-8") as f:   # one record per line
    f.write("[\n" + ",\n".join(json.dumps(s, ensure_ascii=False) for s in data) + "\n]\n")

# ---------------- Excel ----------------
wb = Workbook()
HDR = PatternFill("solid", fgColor="1F7A4D"); HF = Font(bold=True, color="FFFFFF")
cols = [("Rank", 6), ("Startup", 26), ("Relevance /100", 10), ("Stage", 12), ("Country", 14), ("India?", 8), ("Primary Category", 16), ("Subcategory", 26),
        ("Founder(s)", 24), ("Founded", 8), ("What they do", 50), ("USP", 40), ("Major differentiator", 45), ("Business model", 28), ("How they make money", 40),
        ("Technology", 24), ("Can it work in India?", 40), ("Status", 34), ("Verification", 10), ("Funding", 24), ("Tags", 26), ("Website", 30), ("Source", 34), ("Added", 11)]

def sheet(ws, rows):
    for i, (c, w) in enumerate(cols, 1):
        x = ws.cell(1, i, c); x.fill = HDR; x.font = HF; x.alignment = Alignment(wrap_text=True, vertical="center")
        ws.column_dimensions[get_column_letter(i)].width = w
    for r, s in enumerate(rows, 2):
        vals = [r - 1, s["n"], s["score"], s["stage"], s["c"], "Yes" if s["ind"] else "No", s["cat"], s["sub"], s["fo"], s["f"], s["w"], s["usp"], s["diff"], s["bm"],
                s["money"], s["tech"], s["indfit"], s["st"], s["ver"], s["fund"], ", ".join(s["tags"]), s["web"], s["src"], s["disc"]]
        for i, v in enumerate(vals, 1):
            c = ws.cell(r, i, v); c.alignment = Alignment(wrap_text=True, vertical="top")
        for i in (22, 23):
            v = ws.cell(r, i).value
            if v: ws.cell(r, i).hyperlink = v; ws.cell(r, i).font = Font(color="1F7A4D", underline="single")
    ws.freeze_panes = "C2"; ws.auto_filter.ref = f"A1:{get_column_letter(len(cols))}{max(len(rows)+1,2)}"

ws = wb.active; ws.title = "Home"
ws["A1"] = "Global Startup Intelligence Database"; ws["A1"].font = Font(bold=True, size=18, color="1F7A4D")
ws["A2"] = f"Batch 2 · {today} · relevance score is NOT investment attractiveness"
stats = [("Startups researched", len(data)), ("Countries", len({s['c'] for s in data})), ("Sectors", len({s['cat'] for s in data})),
         ("Indian startups", sum(s['ind'] for s in data)), ("V1 (source-verified 2025-26)", sum(s['ver'] == 'V1' for s in data)),
         ("V2 (real; status to re-verify)", sum(s['ver'] == 'V2' for s in data)), ("Historical / closed", len(HIST))]
for i, (k, v) in enumerate(stats, 4):
    ws.cell(i, 1, k); ws.cell(i, 2, v).font = Font(bold=True)
ws.cell(12, 1, "Sheet guide").font = Font(bold=True)
for i, t in enumerate(["Master – all startups, ranked, filterable", "By category sheets", "Crazy Innovations", "Historical", "Next Big Business (30)", "Opportunity Radar", "Tech Glossary"], 13): ws.cell(i, 1, t)
ws.cell(21, 1, "Score = agri relevance×5 + novelty×4 + model×3 + impact×3 + traction×2 + India×2 (0-5 each) + ≤5 combo bonus.")
ws.cell(22, 1, "V2 rows: real company, official site given, current status not re-confirmed Nov 2026.")
ws.column_dimensions["A"].width = 55

sheet(wb.create_sheet("Master"), data)
for cat in sorted({s["cat"] for s in data}):
    sheet(wb.create_sheet(cat.replace("&", "and")[:28]), [s for s in data if s["cat"] == cat])
sheet(wb.create_sheet("Crazy Innovations"), [s for s in data if s["crazy"]])
ws = wb.create_sheet("Historical")
for i, h in enumerate(["Company", "Country", "What happened", "Lesson", "Source"], 1):
    c = ws.cell(1, i, h); c.fill = HDR; c.font = HF
for r, h in enumerate(HIST, 2):
    for i, k in enumerate(["n", "c", "why", "lesson", "src"], 1): ws.cell(r, i, h[k])
for col, w in zip("ABCDE", (22, 14, 40, 50, 50)): ws.column_dimensions[col].width = w
def simple(name, head, rows, widths):
    ws = wb.create_sheet(name)
    for i, h in enumerate(head, 1):
        c = ws.cell(1, i, h); c.fill = HDR; c.font = HF
        ws.column_dimensions[get_column_letter(i)].width = widths[i-1]
    for r, row in enumerate(rows, 2):
        for i, v in enumerate(row, 1): ws.cell(r, i, v).alignment = Alignment(wrap_text=True, vertical="top")
simple("Next Big Business", ["#", "Model", "Concept", "Problem", "How it makes money", "Scalable because", "Works in India?", "Adaptation for India"], [(i+1,)+t for i, t in enumerate(NEXT_BIG)], (4, 30, 40, 30, 30, 30, 14, 45))
simple("Opportunity Radar", ["Gap", "Why it's a gap", "Startup concept", "Related areas"], RADAR, (30, 50, 60, 28))
simple("Tech Glossary", ["Key", "Technology", "Plain-language explanation"], [(k, v[0], v[1]) for k, v in GLOSSARY.items()], (18, 34, 100))
wb.save(os.path.join(OUT, "Global_Startup_Database.xlsx"))

print(len(data), "startups;", Counter(s['ver'] for s in data), "countries", len({s['c'] for s in data}))
