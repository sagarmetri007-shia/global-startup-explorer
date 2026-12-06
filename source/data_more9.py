# -*- coding: utf-8 -*-
"""Batch 11 (6 Dec 2026). V1 = article fetched and read; V2 = headline facts only."""
D11 = "2026-12-06"

def entries(E):
    L = []; a = L.append
    def mk(ver):
        def f(*args, **kw):
            kw["ver"] = ver; kw.setdefault("disc", D11)
            if ver == "V1": kw.setdefault("stat", "Operating")
            a(E(*args, **kw))
        return f
    v1, v2 = mk("V1"), mk("V2")
    v1("Planted","Food & FoodTech","Fermented Plant Meat","Switzerland",None,None,
       "Makes plant-based whole-cut meat using solid-state fermentation and is expanding its plant in Memmingen, Germany.",
       "Whole-cut plant meat made by fermentation, not extrusion alone.","Solid-state fermentation gives a fibrous, meat-like texture.",
       "B2B / B2C","Solid-state fermentation","","Growing",(4,4,4,4,4,3),3,"mycelium",["Alt Protein","Fermentation"],
       "Sells plant-based meat to retail and food service.","Fermented plant protein from Indian pulses is an open idea.",
       st="Operating - EUR 20M (USD 21.6M) venture debt loan from the European Investment Bank (Dec 2026)",fund="EUR 20M EIB venture debt (Dec 2026)",
       src="https://growinagri.substack.com/p/4th-december-2026-growinagri-daily")
    v2("Anubal Fusion","Climate Tech","Climate Tech","India",None,None,
       "Indian B2B climate-tech startup listed in Inc42's weekly funding roundup; the article gives no product description.",
       "Not stated in the source.","Not stated in the source.",
       "B2B","Not stated","","Early-stage",(2,3,3,3,1,5),2,"hardware",["Climate","India-first"],
       "Not stated.","Indian; backed by Rainmatter and Speciale Invest.",
       fund="$2.6M (Dec 2026)",src="https://inc42.com/buzz/from-astrobase-to-secret-alchemist-indian-startups-raised-about-219-mn-this-week/")
    return L
