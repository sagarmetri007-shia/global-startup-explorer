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
today = "2026-12-10"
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
from urllib.parse import quote as _q
try: LI = json.load(open(os.path.join(HERE, "enrich", "linkedin.json"), encoding="utf-8"))
except Exception: LI = {}
def _one(w):
    w = (w or "").strip().replace("\n", " ")
    m = _re.match(r"(.+?[.!?])(\s|$)", w); t = m.group(1) if m else w
    return t if len(t) <= 160 else t[:157].rsplit(" ", 1)[0] + "..."
for s in data:
    if s["c"] == "India":
        s["one"] = _one(s.get("w"))
        s["li"] = LI.get(s["n"]) or "https://www.linkedin.com/search/results/companies/?keywords=" + _q(s["n"])
        s["lis"] = 0 if s["n"] in LI else 1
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

# ---------------- Startup Master Sheet (details, funding, founders, competitors) ----------------
# Fill gaps by dropping research into enrich/out_*.json or enrich/manual.json: [{"n": name, "founders","ceo","founded","hq","met","funding","investors","web","competitors","src"}]
import glob, re
ENR = {}
for fp in sorted(glob.glob(os.path.join(HERE, "enrich", "out_*.json"))) + [os.path.join(HERE, "enrich", "manual.json")]:
    try:
        for r in json.load(open(fp, encoding="utf-8")):
            ENR.setdefault(r["n"], {}).update({k: v for k, v in r.items() if v not in ("", None)})
    except Exception: pass
CEO_STATED = {"InspeCity": "Arindrajit Chowdhury (Founder & CEO)", "Kepler Aerospace": "Navneet Singh (Founder & CEO)"}
def investors_from(s):
    m = _re.search(r"(?:led by|backed by|investors?:?|from)\s+([^;()]+?)(?:\s*\(|;|$)", (s.get("st") or "") + ";")
    return m.group(1).strip() if m else ""
NV = "Not yet verified"
rows = []
for s in data:
    e = ENR.get(s["n"], {})
    peers = [p["n"] for p in data if p["sub"] == s["sub"] and p["n"] != s["n"]][:4] or [p["n"] for p in data if p["cat"] == s["cat"] and p["n"] != s["n"]][:4]
    comp = e.get("competitors") or ("Comparable startups in this database: " + ", ".join(peers) if peers else NV)
    rows.append([s["n"], s["cat"], s["sub"], s["c"], e.get("founded") or s["f"] or NV, e.get("founders") or s["fo"] or NV,
                 CEO_STATED.get(s["n"]) or e.get("ceo") or NV, e.get("met") or "Not publicly documented in sources checked",
                 e.get("funding") or s["fund"] or NV, e.get("investors") or investors_from(s) or NV,
                 e.get("web") or s["web"] or NV, comp, e.get("hq") or "", s["ver"], e.get("src") or s["src"], s["disc"], s.get("one", ""), s.get("li", "")])
HEAD = ["Startup", "Sector", "Sub-sector", "Country", "Founded", "Founder(s)", "CEO", "Where the founders met", "Funding (amount / round / date)",
        "Investors / backers", "Website", "Competitors (or comparable startups)", "HQ", "Verification", "Source", "Added on", "What they do (Indian startups, one line)", "LinkedIn page (Indian startups)"]
WID = [26, 16, 22, 14, 9, 30, 26, 28, 34, 34, 34, 44, 16, 9, 40, 11, 60, 44]
def master(ws):
    ws.append(HEAD)
    for i, w in enumerate(WID, 1):
        c = ws.cell(1, i); c.fill = HDR; c.font = HF; c.alignment = Alignment(wrap_text=True, vertical="center"); ws.column_dimensions[get_column_letter(i)].width = w
    for r in rows: ws.append(r)
    for row in ws.iter_rows(min_row=2):
        for c in row:
            c.alignment = Alignment(wrap_text=True, vertical="top")
            if c.value == NV: c.font = Font(color="999999", italic=True)
        for idx in (10, 14, 17):
            v = row[idx].value
            if v and str(v).startswith("http"): row[idx].hyperlink = v; row[idx].font = Font(color="1F7A4D", underline="single")
    ws.freeze_panes = "B2"; ws.auto_filter.ref = f"A1:{get_column_letter(len(HEAD))}{len(rows)+1}"
wb2 = Workbook(); ws2 = wb2.active; ws2.title = "Startup Master"; master(ws2)
n = wb2.create_sheet("Notes")
for t in ["Startup Master Sheet - rebuilt every time startups are added to the explorer.",
          "'Not yet verified' = no source I have read states it; nothing is guessed.",
          "Competitors: where not researched, the sheet lists comparable startups from the same sub-sector in this database.",
          "CEO / where founders met: only filled when a source states it.", f"Rows: {len(rows)}. Built {today}."]: n.append([t])
n.column_dimensions["A"].width = 110
wb2.save(os.path.join(OUT, "Startup_Master_Sheet.xlsx"))
wbm = __import__("openpyxl").load_workbook(os.path.join(OUT, "Global_Startup_Database.xlsx"))
if "Startup Master" in wbm.sheetnames: del wbm["Startup Master"]
master(wbm.create_sheet("Startup Master", 1)); wbm.save(os.path.join(OUT, "Global_Startup_Database.xlsx"))
print("master sheet rows", len(rows), "with ceo", sum(r[6] != NV for r in rows), "with investors", sum(r[9] != NV for r in rows), "founders", sum(r[5] != NV for r in rows))
