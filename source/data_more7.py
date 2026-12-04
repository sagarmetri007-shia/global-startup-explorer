# -*- coding: utf-8 -*-
"""Batch 9 (4 Dec 2026). V1 = article fetched and read; V2 = headline facts only."""
D9 = "2026-12-04"

def entries(E):
    L = []; a = L.append
    def mk(ver):
        def f(*args, **kw):
            kw["ver"] = ver; kw.setdefault("disc", D9)
            if ver == "V1": kw.setdefault("stat", "Operating")
            a(E(*args, **kw))
        return f
    v1, v2 = mk("V1"), mk("V2")
    v1("Soket AI","Other","Sovereign AI Models","India",2019,"Abhishek Upperwal",
       "Bengaluru lab building open Indian-language AI models; its Eka-1 model covers 22 Indian languages.",
       "Open-weights frontier model trained on 22 Indian languages, small enough to run on a laptop.","Government-backed compute (about 1,536 H100 GPUs via IndiaAI Mission) instead of a pure VC round.",
       "Model licensing / enterprise","Large language models (hybrid architecture, ~3B active parameters)","","Growing",(1,5,3,5,2,5),3,"hardware",["AI","India-first","DeepTech"],
       "Targets defence, banking and cybersecurity customers; no paying customer yet.","Indian from day one; Indian-language models could later serve farmer advisory.",
       crazy=True,st="Operating - $27M seed, about $21M of it IndiaAI Mission compute (Dec 2026)",fund="$27M seed (Dec 2026)",
       src="https://techcrunch.com/2026/12/01/india-leads-sokets-27m-round-after-vcs-doubted-its-ai-model-ambitions")
    v1("Meatly","Food & FoodTech","Cultivated Meat","United Kingdom",None,"Owen Ensor",
       "Makes cultivated chicken for pet food; sold the world's first cultivated pet food in 2025 and is building a 20,000-litre London bioreactor.",
       "First cultivated pet food on shelves.","Cut growth-medium cost to GBP 0.22 per litre and bioreactor costs about 10x.",
       "B2C / B2B","Cultivated meat, protein-free medium","","Growing",(3,5,4,4,4,3),3,"cultivated_meat",["Cultivated Meat","Pet Food"],
       "Sells pet food now; human food later.","India has a large pet-food market but cultivated meat approval is not in place.",
       crazy=True,st="Operating - GBP 10.4M Series A (May 2026); product releases expected 2027",fund="GBP 10.4M Series A; GBP 17.4M total",
       src="https://tech.eu/2026/05/07/meatly-raises-ps104m-to-build-europes-largest-cultivated-meat-bioreactor-facility-in-london/")
    v1("Polybee","Agriculture","Drone Pollination","Singapore",2019,"Siddharth Jadhav",
       "Self-recharging drones that forecast yield and pollinate greenhouse crops with controlled airflow instead of bumblebees.",
       "Drones that pollinate and scout greenhouses on a per-hectare fee.","Hardware, software and field support bundled, so growers buy no drones.",
       "Per-hectare subscription","Autonomous drones, computer vision","","Growing",(5,5,4,4,4,4),4,"pollination",["Drones","Pollination"],
       "Fixed fee per hectare, hardware included.","Indian polyhouse growers could rent pollination and scouting.",
       crazy=True,st="Operating - $4.3M seed (Feb 2026); plans 4,000+ acres in 2026",fund="$4.3M seed (Feb 2026)",
       src="https://agfundernews.com/polybee-raises-4-3m-to-automate-yield-forecasting-and-pollination-with-physical-ai-agents")
    v1("Pythag Tech","Biotech","Cultivated Meat R&D","United States",2023,"Sami Nabulsi, Anne-Sophie Mertgen",
       "Runs lab experiments guided by machine learning to cut cultivated-meat costs, then licenses the processes.",
       "An intelligence layer for cultivated meat, not a meat brand.","Each experiment adds to a proprietary biological dataset that picks the next test.",
       "Licensing","Machine learning, lab automation","","Early-stage",(2,4,4,4,2,3),3,"cultivated_meat",["AI","Cultivated Meat"],
       "Licenses optimised media, cell-line and bioprocess recipes.","Could lower cost barriers for future Indian cultivated-meat players.",
       st="Operating - $4.25M seed led by Azolla Ventures (Oct 2026)",fund="$4.25M seed (Oct 2026)",
       src="https://dealroom.co/news/165179-pythag-tech-raises-4-25m-to-cut-cultivated-meat-costs-with-ai/")
    v2("Nature Robots","Robotics","Field Robots","Germany",None,None,
       "DFKI spin-off with autonomous field robots and software for organic farms, vineyards and solar farms; uses precision lasers on weeds.",
       "Claims up to 90% fewer chemical inputs.","Offers an autonomy platform to machine makers too.",
       "Robots + software","Plant mapping, 3D navigation, laser weeding","","Growing",(5,4,3,4,3,3),3,"laser_weeding",["Robotics","Weeding"],
       "Sells robots and autonomy software.","Organic and vineyard use cases map to Indian grape and spice belts.",
       st="EUR 4M seed (Mar 2026); country inferred from its German AI-institute (DFKI) origin",fund="EUR 4M seed (Mar 2026)",
       src="https://impactalpha.com/nature-robots-lands-e4-million-to-automate-organic-and-regenerative-agriculture/")
    v2("AgriPass","Robotics","Weeding Robots","Israel",None,None,
       "AI-driven robotic weed control that tells crops from weeds selectively.",
       "Human-inspired AI for selective weeding.","Targets US and European growers.",
       "Robots + service","Computer vision, robotics","","Early-stage",(5,4,3,4,2,3),3,"laser_weeding",["Robotics","Weeding"],
       "Sells weeding service or robots.","Weeding labour is costly in India.",
       fund="$7.5M seed (Mar 2026)",src="https://www.roboticstomorrow.com/news/2026/03/05/agripass-raises-75m-seed-round-to-scale-human-inspired-ai-for-adaptive-and-selective-weed-control-across-the-us-and-europe/26214/")
    v2("Remora Robotics","Robotics","Aquaculture Cleaning","Norway",None,None,
       "AI-based net-cleaning system for fish farms.",
       "Robots that clean salmon nets.","AI-guided cleaning at scale.",
       "Hardware + service","Robotics, AI","","Growing",(4,3,3,4,3,3),2,"aqua_tech",["Aquaculture","Robotics"],
       "Sells systems to fish farms.","Aquaculture net fouling is a cost for coastal India too.",
       fund="EUR 13.9M (reported 2025)",src="https://agfundernews.com/the-week-in-agrifoodtech-remora-robotics-nets-16m-big-idea-ventures-new-cohort-austrias-cultivated-meat-ban")
    return L
