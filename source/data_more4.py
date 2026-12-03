# -*- coding: utf-8 -*-
"""Batch 6 (2 Dec 2026). V1 = article fetched/read in this session with date; V2 = real company reported in a dated article, only headline facts."""
D6 = "2026-12-02"

def entries(E):
    L = []; a = L.append
    def mk(ver):
        def f(*args, **kw):
            kw["ver"] = ver; kw.setdefault("disc", D6)
            if ver == "V1": kw.setdefault("stat", "Operating")
            a(E(*args, **kw))
        return f
    v1, v2 = mk("V1"), mk("V2")
    # ---------------- India ----------------
    v1("altM","Climate Tech","Bio-based Chemicals","India",2022,"Apoorv Garg, Yugal Raj Jain",
       "Turns farm waste such as sugarcane bagasse and rice straw into specialty chemicals that replace fossil-based ones.",
       "Fossil-free chemicals for cosmetics, textiles and packaging, made from crop residue.","One feedstock is split into several molecules (cellulose, hemicellulose, lignin) instead of burning it.",
       "B2B materials supplier","Thermochemical biomass processing","","Early-stage",(5,5,4,5,3,5),4,"waste_materials",["Waste to Wealth","India-first","Agriculture"],
       "Sells materials and process know-how to industrial customers.","Built in India for Indian crop residue; stubble and bagasse are abundant.",
       crazy=True,st="Operating - $10.3M Series A led by Rainmatter and Mela Ventures (Nov 2026)",fund="$10.3M Series A (Nov 2026); $3.5M seed (2023)",
       src="https://yourstory.com/2026/11/altm-raises-103m-series-a-funding-rainmatter-mela-ventures")
    v1("Astrobase Space Technologies","SpaceTech","Launch Vehicles","India",2024,"Neeraj Khandelwal, Devakumar Thammisetty, Pawan Kumar, Prashant M",
       "Building a partially reusable orbital rocket around EVEREST, an 800 kN methane-oxygen full-flow staged combustion engine.",
       "India's first full-flow staged combustion rocket engine, a type few have flown.","Attempting the hardest engine cycle first, with ex-ISRO engineers.",
       "Launch services","Methane-oxygen full-flow staged combustion","","Early-stage",(3,5,3,5,3,5),4,"hardware",["Space","India-first","DeepTech"],
       "Launch services for 3-10 tonne payloads.","Directly Indian; supported by IN-SPACe Technology Adoption Fund.",
       crazy=True,st="Operating - engine unveiled Aug 2026, full-scale hot-fire still pending; $75M Series A reported Nov 2026",fund="~$10M seed; $75M Series A (reported Nov 2026)",
       src="https://officechai.com/startups/astrobase-coindcxs-co-founder-new-startup-building-indias-hardest-rocket-engine/")
    v1("Peppermint Robotics","Robotics","Cleaning Robots","India",2019,"Runal Dahiwade",
       "Autonomous floor-cleaning robots for factories, hospitals, airports and warehouses, built and assembled in Pune.",
       "Made-in-India cleaning robots now sold in nine countries.","Own hardware, software and perception; offline 'stealth' robots and cleanroom-qualified models.",
       "Hardware + service","LiDAR, computer vision, proprietary OS","","Growing",(2,3,4,4,5,5),3,"autonomy_kit",["Robotics","India-first"],
       "Sells robots to facility-management companies.","Already Indian; US is its largest market.",
       st="Operating - Rs 100 crore (~$10.5M) pre-Series B, Nov 2026",fund="Rs 100 crore pre-Series B (Nov 2026)",
       src="https://yourstory.com/2026/11/peppermint-robotics-bags-rs-100-cr-in-pre-series-b-funding-round")
    v2("AgNext Technologies","Agriculture","Quality Assessment","India",None,None,
       "AI, computer vision and spectroscopy to grade the quality of agri commodities on its Qualix platform.",
       "Instant, machine-based quality testing of produce and commodities.","Spectroscopy plus AI instead of manual sampling.",
       "SaaS / hardware","Computer vision, spectroscopy","","Growing",(5,3,3,4,3,5),3,"ai_grading",["India-first","AI"],
       "Platform and device subscriptions.","Built for Indian mandis and procurement.",
       src="https://www.thinkwithniche.com/amp/detail/top-10-agritech-startups-in-2026-transforming-the-future-of-indian-agriculture")
    # ---------------- World: crazy ones ----------------
    v1("Heritable Agriculture","Biotech","AI Crop Breeding","United States",None,"Brad Zamft",
       "Google X spinout using machine learning on plant genomes to find trait combinations for yield, water use and soil carbon.",
       "AI plant breeding without gene editing, aiming at 14-18 months instead of up to ten years.","Conventional breeding guided by models trained on thousands of plants in a growth chamber.",
       "R&D / licensing","Machine learning, genomics","https://heritable.ag","Early-stage",(5,5,3,5,3,4),4,"gene_edit",["AI","Genomics","DeepTech"],
       "Breeding and trait services.","Drought- and heat-tolerant crops target sub-Saharan Africa; relevant to rainfed India.",
       crazy=True,st="Operating - launched from Google X Feb 2025; seed from FTW, Mythos, SVG; Gates-backed project",fund="Seed (size undisclosed); Gates Foundation grant",
       src="https://techcrunch.com/2025/02/02/google-x-spins-out-heritable-agriculture-a-startup-using-ai-to-improve-crop-yield/")
    v1("Krokos Bio","Biotech","Plant Cell Culture","United States",2024,"Jacob Lang, Emma Skoog",
       "Grows saffron stigma cells in bioreactors instead of crocus fields.",
       "Lab-grown saffron, the world's priciest spice, without farmland.","Plant cell culture with an added yield step; co-manufacturer model.",
       "B2B ingredient","Plant cell culture, bioreactors","https://krokos.bio","Early-stage",(5,5,3,4,2,4),3,"synbio",["Biotech","Food"],
       "Sells food-grade saffron powder via ingredient partners.","India's saffron imports and Kashmir supply shortfalls make this relevant.",
       crazy=True,st="Operating - backed by Big Idea Ventures (amount undisclosed)",fund="Big Idea Ventures (undisclosed)",
       src="https://agfundernews.com/krokos-bio-enters-plant-cell-culture-with-saffron-tech-as-cracks-emerge-in-botanical-supply-chains")
    v1("Muju Earth (Aeropod)","Agriculture","Soil Health","United Kingdom",None,"Ifeoluwa Afolayan, Wangyang Hu",
       "A fingernail-sized capsule planted with seeds that bursts open and loosens compacted soil.",
       "Soil aeration with no tilling pass: planted with the seed.","Mechanical capsule, not a robot or machine; claims about half the tilling cost.",
       "Per-hectare sales","Biodegradable capsules","","Early-stage",(5,5,4,4,2,4),3,"soil_sensing",["Soil","Hardware"],
       "Per-hectare sales; planned licensing.","Compacted soils are widespread in India; low-cost capsule fits smallholders.",
       crazy=True,st="Operating - 9 farmers in paid UK trials, 30+ waitlisted (Sep 2026)",
       src="https://techcrunch.com/2026/09/25/the-aeropod-automates-soil-aeration-without-robotics-see-it-at-techcrunch-disrupt/")
    v1("Traitomic","Biotech","Trait Discovery","Denmark",None,None,
       "Carlsberg spinout whose FIND-IT platform discovers crop traits without genetic modification.",
       "Gene-editing-like outcomes without gene editing.","Induced variation plus screening, usable where GM is restricted.",
       "R&D / licensing","Induced genetic variation, screening","","Growing",(5,4,3,5,3,4),3,"gene_edit",["Genomics","DeepTech"],
       "Trait development partnerships and licensing.","Non-GM traits suit Indian regulatory limits on GM crops.",
       st="Operating - EUR 20M Series A (Nov 2026)",fund="EUR 20M Series A (Nov 2026)",
       src="https://agfundernews.com/carlsberg-spinout-traitomic-lands-22m-to-speed-up-trait-discovery-and-development")
    v1("Matr Foods","Food & FoodTech","Fermented Protein","Denmark",None,None,
       "Makes organic meat alternatives by solid-state fungal fermentation; opened a plant for up to 4,000 tonnes.",
       "Mycelium meat made at industrial scale.","Solid-state fermentation rather than liquid tanks.",
       "B2B / B2C","Solid-state fungal fermentation","","Growing",(4,4,4,4,4,3),3,"mycelium",["Alt Protein","Fungi"],
       "Sells meat alternatives to retail and food service.","Fermented protein from Indian grain by-products is an open opportunity.",
       st="Operating - plant opened Nov 2026; EUR 40M raised in 2025",fund="EUR 40M (2025)",
       src="https://agfundernews.com/can-solid-state-fermentation-deliver-on-alt-meats-promise-matr-foods-opens-industrial-scale-plant")
    v2("Beewise","Agriculture","Pollination","Israel",None,None,
       "Robotic beehive (Beehome) that monitors colonies 24/7 and treats threats without a beekeeper.",
       "Beehive run by AI and robots.","Thermally regulated hive with automatic feeding and pest response.",
       "Hardware + service","Robotics, computer vision","https://beewise.io","Established",(5,5,4,5,4,4),4,"pollination",["Robotics","Pollination"],
       "Sells or leases Beehomes; pollination services.","Pollination-short crops in India could use hive-as-a-service.",
       crazy=True,st="Operating per 2022 and 2026 coverage; $80M Series C (2022)",fund="$80M Series C; $120M+ total",
       src="https://en.globes.co.il/en/article-israeli-bee-protection-co-beewise-raises-80m-1001407622")
    v2("Canopii","Agriculture","Vertical Farming","United States",None,None,
       "Fully automated greenhouses that use robots to grow leafy greens and herbs close to grocery stores.",
       "Robot-run greenhouses near the shop.","Automation to cut labour in local greens production.",
       "Produce sales","Greenhouse robotics","","Early-stage",(5,4,3,4,2,3),2,"vertical_farm",["Vertical Farming","Robotics"],
       "Sells produce.","Labour-light protected cultivation near cities is relevant to India.",
       src="https://sunset.com/lifestyle/tech/techcrunch-disrupt-2026-tech-products")
    v2("Colossal Biosciences","Biotech","De-extinction","United States",None,None,
       "Biotech company pursuing de-extinction and species preservation.",
       "Bringing extinct species back with genetic engineering.","Biggest-name de-extinction programme.",
       "R&D","Genetic engineering","https://colossal.com","Growing",(1,5,2,4,4,1),1,"synbio",["Biotech","Conservation"],
       "Funded by investors; spins out technologies.","Conservation relevance only.",
       crazy=True,src="https://sunset.com/lifestyle/tech/techcrunch-disrupt-2026-tech-products")
    v2("Mosqitter","Other","Pest Control","Ukraine",None,None,
       "Mosquito traps that mimic human heat, light, scent and CO2 to draw insects into a net, without insecticide.",
       "Chemical-free mosquito trap.","Copies human attraction signals.",
       "Hardware","Heat/light/CO2 attractant","","Growing",(1,3,3,3,3,3),1,"hardware",["Pest Control","Hardware"],
       "Sells traps.","Vector-borne disease is a major issue in India.",
       st="Listed at TechCrunch Disrupt 2026; coverage describes the product differently (trap vs early-warning sensor network) - confirm before relying",src="https://sunset.com/lifestyle/tech/techcrunch-disrupt-2026-tech-products")
    v2("BugBiome","Agriculture","Biologicals","United Kingdom",None,None,
       "Norwich-based maker of microbial insecticides.",
       "Microbe-based crop protection.","Biological alternative to chemical insecticides.",
       "B2B","Microbial biocontrol","","Early-stage",(5,3,3,4,2,3),2,"biologicals",["Biologicals"],
       "Sells biocontrol products.","Bio-pesticide demand is rising in India.",
       fund="GBP 2.5M total (GBP 1M seed + grants), Dec 2026",src="https://www.aixpoint.de/en/agtech-news")
    v2("Aqura Systems","Agriculture","Aquaculture","United Kingdom",None,None,
       "Fish-farm monitoring robot from Scotland.",
       "Robot that watches over fish farms.","Autonomous monitoring of pens.",
       "Hardware","Robotics","","Early-stage",(4,3,3,3,2,3),2,"aqua_tech",["Aquaculture","Robotics"],
       "Sells robots/service to fish farms.","Shrimp and fish farming in India needs better monitoring.",
       fund="GBP 2.1M led by Archangels (Nov 2026)",src="https://www.aixpoint.de/en/agtech-news")
    v2("Forever Feed","Agriculture","Livestock Feed","United States",None,None,
       "Sprouted feed for dairy cows.","Fresh sprouted feed grown on the dairy.","On-site sprouting systems.",
       "Equipment + feed","Sprouting systems","","Early-stage",(5,3,3,3,3,4),2,"vertical_farm",["Dairy","Feed"],
       "Sells systems/feed to dairies.","Fodder shortage is a key Indian dairy issue.",
       fund="$15M contract at Bar-20 dairy (Nov 2026)",src="https://www.aixpoint.de/en/agtech-news")
    v2("Volare","Food & FoodTech","Insect Protein","Finland",None,None,
       "Insect protein producer that opened its first industrial factory.","Industrial-scale insect protein in Finland.","Built a first commercial plant.",
       "B2B","Insect rearing","","Growing",(4,4,3,4,3,3),3,"insect_protein",["Insect Protein"],
       "Sells protein for food and feed.","Feed protein import substitute potential.",
       fund="EUR 7.1M secured (Oct 2026)",src="https://www.aixpoint.de/en/agtech-news")
    v2("IMIO","Climate Tech","Carbon & Nutrient Credits","United States",None,None,
       "Turns crop residue into nutrient credits.","Crop residue becomes a credit.","Nutrient credits from residue.",
       "Marketplace","Residue processing","","Early-stage",(4,4,3,4,2,4),3,"carbon_credit",["Waste to Wealth"],
       "Sells credits.","Stubble burning in India makes this relevant.",
       fund="$12M seed (Oct 2026)",src="https://www.aixpoint.de/en/agtech-news")
    v2("Marble Imaging","SpaceTech","Earth Observation","Germany",None,None,
       "Earth-observation satellite constellation.","Own satellites for imagery.","Small-sat constellation from Bremen.",
       "Data services","Satellite imaging","","Early-stage",(3,3,3,3,2,3),2,"remote_sensing",["Space"],
       "Sells imagery.","Crop monitoring from space.",
       fund="EUR 6M seed extension, EUR 11.3M total (Nov 2026)",src="https://www.aixpoint.de/en/agtech-news")
    v2("eAgronom","Climate Tech","Soil Carbon","Estonia",None,None,
       "Soil carbon credits for farmers.","Credits from farm practice.","Verra-issued credits.",
       "Marketplace","MRV","","Growing",(5,3,3,4,3,3),2,"carbon_credit",["Carbon"],
       "Sells credits.","Carbon markets are emerging in India.",
       fund="62,420 credits issued, second Verra round (Nov 2026)",src="https://www.aixpoint.de/en/agtech-news")
    v2("Farmwave","Agriculture","Harvest Analytics","United States",None,None,
       "Cameras and AI track grain loss during harvest so farmers can adjust combine settings.",
       "Live view of grain loss.","Edge AI on rugged tablets, works without Wi-Fi.",
       "SaaS","Computer vision","","Growing",(5,3,3,4,3,3),2,"ai_grading",["AI","Harvest"],
       "Subscription.","Harvest losses are high in India.",
       src="https://www.fastcompany.com/91612040/food-agriculture-next-big-things-in-tech-2026")
    return L
