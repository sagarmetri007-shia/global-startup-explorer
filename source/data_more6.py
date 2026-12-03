# -*- coding: utf-8 -*-
"""Batch 8 (3 Dec 2026, evening). V1 = article fetched and read; V2 = headline facts only."""
D8 = "2026-12-03"

def entries(E):
    L = []; a = L.append
    def mk(ver):
        def f(*args, **kw):
            kw["ver"] = ver; kw.setdefault("disc", D8)
            if ver == "V1": kw.setdefault("stat", "Operating")
            a(E(*args, **kw))
        return f
    v1, v2 = mk("V1"), mk("V2")
    v1("Impensus Electronics","Agriculture","Post-harvest & Ripening","India",None,"Guru Vignesh V, Dinesh Narayanan",
       "Controls ethylene, temperature and humidity inside ripening and storage chambers for bananas, mangoes, apples and mushrooms.",
       "Ripening chambers that are measured and controlled, not guessed.","IIT Madras incubated; partners include BigBasket and distributors for Hyperpure and Zepto.",
       "Hardware + platform","Ethylene sensing and control","","Early-stage",(5,3,4,4,3,5),4,"ripening_coating",["Post-harvest","India-first","IoT"],
       "Sells controlled-environment systems to ripeners and distributors.","Built in India for Indian fruit; carbide ripening is a known problem it replaces.",
       st="Operating - US$217K pre-Series A (May 2026)",fund="US$217K pre-Series A (May 2026)",
       src="https://dealroom.co/news/130518-impensus-electronics-raises-1-6-crore-pre-series-a-for-ripening-chamber/")
    v1("Jaipur Robotics","Robotics","Waste Vision","Switzerland",2024,"Ermes Zamboni, Nikhil Prakash",
       "AI cameras that watch waste piles at waste-to-energy plants and warn crane operators about hazardous items.",
       "Trained on 50M+ waste images; reports up to 99% hazard detection.","Software layer over existing plants; crane automation is next.",
       "B2B SaaS + hardware","Computer vision, industrial cameras","","Early-stage",(1,4,4,4,3,5),3,"autonomy_kit",["AI","Waste","India engineering"],
       "Sells systems to waste-to-energy plant operators.","Swiss company with its engineering team in Bengaluru and an Indian entity planned by end-2026.",
       st="Operating - EUR 4.3M seed (Sep 2026)",fund="EUR 4.3M seed; ~$6M total",
       src="https://inc42.com/?p=571463")
    v1("Edonia","Food & FoodTech","Algae Protein","France",None,None,
       "Makes spirulina (microalgae) protein as an alternative to meat.",
       "Meat alternative grown from algae.","Scaling spirulina production for protein.",
       "B2B / B2C","Microalgae cultivation","","Growing",(4,4,3,4,3,4),3,"vertical_farm",["Alt Protein","Algae"],
       "Sells protein ingredients and products.","Spirulina is already cultivated in India; scale-up and cost are the question.",
       st="Operating - EUR 15M raised (Oct 2026)",fund="EUR 15M (Oct 2026)",
       src="https://agfundernews.com/agrifood-signals-edonia-raises-funds-to-scale-spirulina-protein-ai-agents-for-restaurants-pepsico-does-vr")
    v1("Myca","Agriculture","AI Field Operations","India",None,None,
       "AI agents that manage field operations for agribusinesses.",
       "AI agents instead of field-staff spreadsheets.","Targets agribusiness operations rather than farmers directly.",
       "SaaS","AI agents","","Early-stage",(4,3,3,3,1,5),3,"ai_grading",["AI","India-first"],
       "Software subscriptions.","Indian from day one.",
       st="Operating - $1.3M pre-seed (Oct 2026)",fund="$1.3M pre-seed (Oct 2026)",
       src="https://agfundernews.com/agrifood-signals-edonia-raises-funds-to-scale-spirulina-protein-ai-agents-for-restaurants-pepsico-does-vr")
    v1("hexafarms","Agriculture","Greenhouse Monitoring","Germany",None,None,
       "Greenhouse sensors and scouting robots sold as a subscription.",
       "Robots that scout plants for you.","Hardware-as-a-service model.",
       "Subscription","Sensors, scouting robots","","Early-stage",(5,3,4,3,2,3),3,"autonomy_kit",["Greenhouse","Robotics"],
       "Subscription for sensors and robots.","Protected cultivation in India could use scouting as a service.",
       st="Operating - EUR 4.8M (Oct 2026)",fund="EUR 4.8M (Oct 2026)",
       src="https://agfundernews.com/agrifood-signals-edonia-raises-funds-to-scale-spirulina-protein-ai-agents-for-restaurants-pepsico-does-vr")
    v1("BioLinker","Biotech","Biodiversity Screening","Brazil",None,None,
       "Building an automated biotech lab in the Amazon to turn rainforest biodiversity into discoveries.",
       "A robotic lab inside the rainforest.","Screens biodiversity on site instead of shipping samples.",
       "R&D partnerships","Lab automation","","Early-stage",(3,5,3,4,1,3),2,"synbio",["Biotech","Biodiversity"],
       "Licences and partnerships on discoveries.","India's biodiversity-rich regions could host similar labs.",
       crazy=True,st="Operating - $1.7M raised (Oct 2026)",fund="$1.7M (Oct 2026)",
       src="https://agfundernews.com/agrifood-signals-edonia-raises-funds-to-scale-spirulina-protein-ai-agents-for-restaurants-pepsico-does-vr")
    return L
