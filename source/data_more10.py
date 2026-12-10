# -*- coding: utf-8 -*-
"""Batch 12 (10 Dec 2026). V2 = headline facts from one article read (AgFunderNews roundups, 15 Oct 2026 / Myca 7 Oct 2026)."""
D12 = "2026-12-10"
SRC = "https://agfundernews.com/agrifood-signals-indias-scimplify-nets-25m-deere-funds-food-security-usda-funds-seed-research"

def entries(E):
    L = []; a = L.append
    def v2(*args, **kw):
        kw["ver"] = "V2"; kw.setdefault("disc", D12); a(E(*args, **kw))
    v2("Scimplify","Climate Tech","Bio-based Chemicals","India",None,"Salil Srivastava, Dheeraj Dhingra",
       "Indian specialty-chemicals platform; Hitachi Ventures led a $25M strategic round in Oct 2026.",
       "Not stated in the source.","Not stated in the source.","B2B","Not stated","","Growing",(3,3,3,3,3,5),3,"hardware",["Chemicals","India-first"],
       "Not stated.","Indian; relevant to agri-input and bio-chemical supply chains.",
       fund="$25M strategic round led by Hitachi Ventures (Oct 2026)",src=SRC)
    v2("Stenon","Agriculture","Soil Sensing","Germany",None,None,
       "Soil-sensing technology company; Yara Growth Ventures invested (amount undisclosed).",
       "Not stated in the source.","Not stated in the source.","B2B","Soil sensing","","Early-stage",(5,3,3,4,2,3),3,"hardware",["Soil","Sensors"],
       "Not stated.","Soil sensing could suit large Indian farms; cost needs to fall.",
       fund="Undisclosed, from Yara Growth Ventures (Oct 2026)",src=SRC)
    v2("Molagri","Agriculture","Biopesticides","Canada",None,None,
       "Builds 'updatable' biopesticides; raised $5.8M.",
       "Biopesticides designed to be updated over time.","Not stated in the source.","B2B","Biologicals","","Early-stage",(5,4,3,4,2,3),3,"hardware",["Biologicals","Crop protection"],
       "Not stated.","Updatable biologicals could help with Indian pest resistance; needs local registration.",
       fund="$5.8M (Oct 2026)",src=SRC)
    v2("OlsAro","Agriculture","Salt-tolerant Crops","Sweden",None,None,
       "Developing salt-tolerant wheat, nearing market; raised a $5.5M seed round with AgFunder among investors.",
       "Salt-tolerant wheat.","Not stated in the source.","B2B","Crop genetics","","Early-stage",(5,4,3,5,2,4),4,"hardware",["Seeds","Climate adaptation"],
       "Not stated.","Salinity hits large areas of Indian farmland; relevant to Punjab, Haryana, Gujarat.",
       fund="$5.5M seed, AgFunder among investors (Oct 2026)",src=SRC)
    v2("CarbonFarm","Climate Tech","Low-emission Rice & Carbon","France",None,None,
       "Targets methane emissions from rice cultivation; raised EUR 7M.",
       "Methane cuts in rice.","Not stated in the source.","B2B","Carbon programs","","Early-stage",(5,3,3,5,2,5),4,"hardware",["Methane","Rice"],
       "Not stated.","India is a major rice grower; methane programs are a direct fit.",
       fund="EUR 7M (Oct 2026)",src=SRC)
    v2("BloomX","Agriculture","Pollination","Israel",None,None,
       "Pollination technology company; raised a $13M Series A led by Elah Fund.",
       "Not stated in the source.","Not stated in the source.","B2B","Pollination tech","","Growing",(5,4,3,4,3,3),3,"hardware",["Pollination"],
       "Not stated.","Pollination gaps hit Indian horticulture crops.",
       fund="$13M Series A led by Elah Fund (Oct 2026)",src=SRC)
    return L
