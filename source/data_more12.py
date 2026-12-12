# -*- coding: utf-8 -*-
"""Batch 14 (12 Dec 2026, India focus). V2 = headline facts from one article read each."""
D = "2026-12-12"
WRAP = "https://india.entrepreneur.com/business-news/weekly-wrap-nuva-leads-funding-with-usd-200-mn-raise-no-tech-ipos-or-acquisitions-recorded"
INAARA = "https://greenqueen.com.hk/inaara-neofoods-funding-plant-based-protein-functional-nutrition-ai-india"
ARB = "https://www.greenqueen.com.hk/?p=87069"

def entries(E):
    L = []; a = L.append
    def v2(*args, **kw):
        kw["ver"] = "V2"; kw.setdefault("disc", D); a(E(*args, **kw))
    v2("Inaara NeoFoods","Food & FoodTech","Plant-based Ingredients","India",2026,"Pankaj Khandelwal, Purnima, Ashwin Raghuwanshi, Ved Agarwal",
       "Mumbai company running an AI-led 'farm to formulation' platform for plant-based proteins, fibres, lipids and starches for food and beverage makers.",
       "Farm-to-formulation platform for plant-based ingredients.","Not stated in the source.","B2B","AI-led ingredient formulation","","Early-stage",(5,4,3,4,2,5),5,"hardware",["Plant protein","Pulses"],
       "Sells plant-based ingredients to CPG brands.","Uses Indian pulses and soy; direct agri-value-chain fit.",
       fund="INR 21 crore (about $2.2M) seed (Aug 2026), from individual investors and entrepreneurs",src=INAARA,st="Founders per the source: Pankaj Khandelwal and Purnima (co-CEOs), Ashwin Raghuwanshi (COO), Ved Agarwal (CBO). Mumbai.")
    v2("Arboreal Bioinnovations","Biotech","Functional Ingredients","India",2018,"Swati Pandey, Manish Chauhan",
       "Lucknow company making yeast and plant proteins, sweeteners, cacao ingredients and marine collagen for food, beverage and nutraceutical brands.",
       "Fermentation-based functional ingredients under several product lines.","Not stated in the source.","B2B","Fermentation","","Growing",(4,4,3,4,3,5),5,"hardware",["Yeast protein","Sweeteners"],
       "Sells ingredients to food and nutraceutical brands.","Indian biomanufacturing for food ingredients.",
       fund="Series A led by EAAA Alternatives and Omnivore, with Rainmatter by Zerodha (Aug 2026). The article gives both INR 23 crore and $24.2M, which don't match; confirm before using.",src=ARB,st="CEO Swati Pandey; COO Manish Chauhan. Lucknow.")
    v2("Nuva","Other","AI Chips","India",None,None,
       "Bengaluru company building general-purpose CPUs for AI; raised a $200M Series A.",
       "General-purpose CPUs designed for AI workloads.","Not stated in the source.","B2B","Chip design","","Growing",(1,4,3,4,2,5),2,"hardware",["AI","Semiconductors"],
       "Not stated.","Indian deep-tech; only indirect relevance to agriculture.",
       fund="$200M Series A led by Coatue, with Arm participating (Dec 2026)",src=WRAP)
    v2("ANRA Technologies","Other","Drone Tech","India",None,None,
       "Delhi drone-technology company building communication and airspace systems; raised a $10.3M Series B.",
       "Not stated in the source.","Not stated in the source.","B2B","Drone systems","","Growing",(3,3,3,3,3,5),4,"hardware",["Drones","Airspace"],
       "Not stated.","Drone infrastructure is relevant to agri-drone operations.",
       fund="$10.3M Series B led by Harbert, with Silicon Road, Osage, Ocean Azul and Reinventure Capital (Dec 2026)",src=WRAP)
    v2("Baaz","Other","EV Mobility","India",None,None,
       "Delhi EV company with electric scooters and battery swapping; raised a $5M Series B.",
       "Electric scooters with battery swapping.","Not stated in the source.","B2C","Battery swapping","","Growing",(1,3,3,3,3,5),2,"hardware",["EV","Battery swapping"],
       "Not stated.","Indirect; rural last-mile EV idea.",
       fund="$5M Series B from Big Capital and Kalaari Capital, plus angel Aravind Sanka (Dec 2026)",src=WRAP)
    v2("NeuralGarage","Other","Generative AI","India",None,None,
       "Bengaluru generative-AI company known for video lip-sync; raised a $3M Series A.",
       "Video lip-sync with generative AI.","Not stated in the source.","B2B","Generative video","","Early-stage",(1,3,3,3,2,5),2,"hardware",["GenAI","Video"],
       "Not stated.","Indirect: could localise farm advisory video into Indian languages.",
       fund="$3M Series A led by Navam Capital, with Exfinity Ventures (Dec 2026)",src=WRAP)
    v2("Secret Alchemist","Other","Consumer Goods","India",None,None,
       "Mumbai maker of clean perfumes and hair fragrances; raised a $6M Series A.",
       "Clean-ingredient perfumes and hair fragrances.","Not stated in the source.","B2C","Consumer brand","","Growing",(2,2,3,2,3,5),2,"hardware",["Fragrance","D2C"],
       "Not stated.","Floral ingredients could link to Indian flower growers.",
       fund="$6M Series A co-led by Unilever Ventures and DSG Consumer Partners (Dec 2026)",src=WRAP)
    return L
