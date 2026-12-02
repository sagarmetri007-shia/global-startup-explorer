# -*- coding: utf-8 -*-
"""Batch 2 entries. V1 = existence + recent funding/news confirmed by a search result in Nov 2026 (source = that article);
other details (founders, USP) are analyst summaries; V2 = real company, official site, status not re-checked."""
D3 = "2026-11-22"

def entries(E):
    V1 = dict(ver="V1", stat="Operating", disc=D3)
    L = []
    a = L.append
    # ---------------- V1: confirmed by news/funding sources ----------------
    a(E("Orchard Robotics","Agriculture","Precision Agriculture","United States",None,"Charlie Wu",
        "Camera system mounted on ordinary orchard equipment that builds tree-by-tree data for apples and other fruit.",
        "Turns every tractor pass into a per-tree crop map.","Retrofits existing equipment - no new robot needed - and sells 'AI farming' data.",
        "SaaS + hardware","Computer vision, AI","https://orchardrobotics.com","Early-stage",(5,4,4,4,3,3),4,"remote_sensing",["AI","Robotics","Horticulture"],
        "Subscription per orchard acre for data and decisions.","Retrofit camera model suits Indian apple, mango and grape orchards if priced per acre.",
        st="Operating - $22M raise reported Sept 2025",fund="$22M (Sept 2025)",src="https://techcrunch.com/2025/09/03/orchard-robotics-founded-by-a-thiel-fellow-cornell-dropout-raises-22m-for-farm-vision-ai",**{k:v for k,v in V1.items() if k!='stat'},))
    a(E("Bonsai Robotics","Agriculture","Agri Robotics & Automation","United States",None,None,
        "Vision-based autonomy for tractors and farm equipment in orchards and vineyards (works without GPS under canopy).",
        "Autonomy that works where GPS fails - under tree canopies.","Vision-first navigation instead of satellite positioning.",
        "Software + hardware","Vision AI, autonomy","https://www.bonsai-robotics.com","Growing",(5,4,4,4,3,3),4,"autonomy_kit",["Robotics","AI"],
        "Sells autonomy kits and subscription to orchard growers.","Dense Indian orchards are exactly the GPS-poor setting it targets.",
        st="Operating - $15M raise reported",fund="$15M (reported)",src="https://www.thepacker.com/news/packer-tech/bonsai-robotics-secures-15m-advance-ai-solutions-ag",**{k:v for k,v in V1.items() if k!='stat'}))
    a(E("Agovor","Agriculture","Agri Robotics & Automation","New Zealand",None,None,
        "New Zealand robotics startup building farm automation; raised a NZ pre-seed round.",
        "Early robotics play from a small but agri-heavy ecosystem.","Kiwi horticulture roots.",
        "Hardware / RaaS (early)","Robotics","https://www.startupdaily.net/topic/funding/kiwi-agtech-robotics-startup-agovor-plants-3-million-in-pre-seed/","Experimental",(5,3,3,3,1,2),2,"autonomy_kit",["Robotics"],
        "Not yet established - pre-seed.","Too early to judge.",
        st="Early - pre-seed round reported",fund="$3M pre-seed (reported)",src="https://www.startupdaily.net/topic/funding/kiwi-agtech-robotics-startup-agovor-plants-3-million-in-pre-seed/",**{k:v for k,v in V1.items() if k!='stat'}))
    a(E("BioConsortia","Agriculture","Agri Inputs","United States",None,None,
        "Microbial seed treatments (including nitrogen-fixing microbes) found through a large screening platform.",
        "Finds microbes that give crops nitrogen and stress tolerance.","AI-assisted screening of the plant microbiome for winning strains.",
        "B2B - licensing/sales","Microbiology, AI","https://www.bioconsortia.com","Growing",(5,5,4,5,3,3),5,"microbial_n",["Biotech","AI"],
        "Licences products to seed and input majors.","Microbial N-fixers matter given India's fertiliser import bill.",
        st="Operating - $15M raise reported",fund="$15M (reported)",src="https://global-agriculture.com/investment-startups/bioconsortia-raises-15-million-to-scale-microbial-nitrogen-fixing-seed-treatment",**{k:v for k,v in V1.items() if k!='stat'}))
    a(E("BioPrime Agrisolutions","Agriculture","Biological Crop Protection","India",None,None,
        "Pune-based maker of biological crop-protection products.",
        "Indian biologicals developer for crop protection.","Local R&D for Indian crops and pests.",
        "B2B2C - distribution","Biologicals","https://www.bioprimeagri.com","Growing",(5,4,3,4,3,5),3,"biologicals",["Biotech","India-first"],
        "Sells via distributors and retailers.","Native.",
        st="Operating - $6M Series A reported Oct 2024",fund="$6M Series A (Oct 2024)",src="https://yourstory.com/2024/10/biologicals-startup-bioprime-seriesa-round",**{k:v for k,v in V1.items() if k!='stat'}))
    a(E("Fyteko","Agriculture","Biological Crop Protection","Belgium",None,None,
        "Designs plant biomolecules that protect and enhance crops.",
        "Biomolecules inspired by plant defence.","Molecule discovery rather than microbes.",
        "B2B licensing","Plant biochemistry, AI","https://fyteko.com","Early-stage",(5,5,3,4,2,3),4,"biologicals",["Biotech"],
        "Licensing and co-development.","Relevant for residue-free horticulture.",
        st="Operating - EUR 13M raise reported",fund="EUR 13M (reported)",src="https://siliconcanals.com/belgian-agritech-startup-fyteko-lands-e13m/",**{k:v for k,v in V1.items() if k!='stat'}))
    a(E("SugaROx","Agriculture","Biostimulants","United Kingdom",None,None,
        "Precision biostimulant based on trehalose-6-phosphate that helps crops produce more grain.",
        "A plant-sugar signal that boosts yield and resilience.","Turns a plant signalling molecule into a spray.",
        "B2B2C","Plant biochemistry","https://sugarox.com","Early-stage",(5,5,3,4,2,3),3,"biologicals",["Biotech"],
        "Sells biostimulant products.","Wheat and rice are the natural Indian markets.",
        st="Operating - GBP 2.5M raise reported",fund="GBP 2.5M (reported)",src="https://pulse2.com/sugarox-2-5-million-raised-to-accelerate-precision-biostimulant-commercialization/",**{k:v for k,v in V1.items() if k!='stat'}))
    a(E("Wild Bioscience","Biotech","Plant Genetics","United Kingdom",None,None,
        "Gene-edits photosynthesis to make crops more productive.",
        "Re-engineering photosynthesis itself.","Targets the plant's energy engine, not just disease or herbicide traits.",
        "B2B licensing","Gene editing, computational biology","https://www.wildbioscience.com","Growing",(5,5,4,5,2,4),5,"gene_edit",["Agriculture","Biotech","DeepTech"],
        "Licenses traits to seed companies.","Higher yield per acre fits India; regulation of gene-edited crops is the key variable.",
        crazy=True,st="Operating - $60M raise reported",fund="$60M (reported)",src="https://agfundernews.com/the-week-in-agrifoodtech-wild-bioscience-raises-60m-starship-lands-50m-new-eu-agrifood-grants",**{k:v for k,v in V1.items() if k!='stat'}))
    a(E("Trace Genomics","Agriculture","Soil Microbiome","United States",None,None,
        "Soil DNA testing to measure soil health and disease risk.",
        "Reads the soil's DNA.","Soil microbiome sequencing at farm scale.",
        "B2B - testing + advice","Metagenomics","https://www.tracegenomics.com","Growing",(5,4,4,4,3,3),3,"microbiome",["Biotech","AI"],
        "Test and subscription fees.","Soil-health card programmes could integrate this.",
        st="Operating - $10.5M raise reported",fund="$10.5M (reported)",src="https://agfundernews.com/the-week-in-agrifoodtech-captain-fresh-reels-in-25m-trace-genomics-lands-10-5m-new-beef-at-beyond-meat",**{k:v for k,v in V1.items() if k!='stat'}))
    a(E("ClimateAI","Climate Tech","Climate Intelligence","United States",None,None,
        "Climate-risk forecasting for agriculture and supply chains.",
        "Predicts local climate risk months ahead for crops.","Focus on multi-season agri forecasts for companies.",
        "B2B SaaS","AI, climate modelling","https://climate.ai","Growing",(4,4,4,4,3,4),4,"parametric_ins",["AI","Agriculture"],
        "Enterprise subscription.","Useful for Indian agri-corporates and insurers.",
        st="Operating - $22M raise reported",fund="$22M (reported)",src="https://agfundernews.com/the-week-in-agrifoodtech-climateai-raises-22m-legit-group-cooks-up-13m-farm-one-reopens",**{k:v for k,v in V1.items() if k!='stat'}))
    a(E("Alt Carbon","Climate Tech","Carbon Removal","United States",None,None,
        "Carbon removal via enhanced rock weathering on farmland, including projects in India.",
        "Spread crushed rock on fields so it locks away CO2 for centuries.","Combines farm soil benefits with carbon-removal credits.",
        "B2B carbon-removal credits","Geochemistry, MRV","https://www.alt-carbon.com","Early-stage",(4,5,4,4,2,4),3,"enhanced_weathering",["Agriculture","ClimateTech"],
        "Sells carbon-removal credits.","Projects in Indian soils (acidic, tropical) are the key test.",
        crazy=True,st="Operating - $12M raise reported",fund="$12M (reported)",src="https://agfundernews.com/the-week-in-agrifoodtech-david-raises-75m-alt-carbon-nets-12m-deere-scoops-up-sentera",**{k:v for k,v in V1.items() if k!='stat'}))
    a(E("Mombak","Climate Tech","Carbon Credits","Brazil",None,None,
        "Large-scale rainforest restoration in the Amazon financed by carbon credits.",
        "Turns degraded farmland back into forest, sold as removal credits.","Planting native mixed forest at industrial scale.",
        "B2B carbon credits","Reforestation, MRV","https://mombak.com","Growing",(4,4,4,4,3,2),2,"carbon_credit",["Agriculture","ClimateTech"],
        "Sells credits to corporates.","Agroforestry on degraded Indian land is analogous.",
        st="Operating - $17M debt reported",fund="$17M debt (reported)",src="https://agfundernews.com/mombak-lands-17m-week-in-agrifoodtech",**{k:v for k,v in V1.items() if k!='stat'}))
    a(E("BinSentry","Agriculture","Precision Agriculture","United States",None,None,
        "Sensors that measure feed and grain levels in bins to automate resupply.",
        "Know how much feed is in every bin without climbing it.","Cheap sensor + route planning for feed suppliers.",
        "SaaS + hardware","IoT, AI","https://www.binsentry.com","Growing",(4,3,4,3,4,2),3,"soil_sensing",["IoT","Supply Chain"],
        "Subscription to feed mills and producers.","Poultry/feed-mill chain could use it.",
        st="Operating - $25M raise reported",fund="$25M (reported)",src="https://agfundernews.com/agrifood-signals-binsentry-bags-another-25m-lloyds-backs-regen-ag-zepto-ipo",**{k:v for k,v in V1.items() if k!='stat'}))
    a(E("Doktar","Agriculture","Precision Agriculture","Turkey",None,None,
        "Soil and plant sensors with advisory for farmers in Turkey and emerging markets.",
        "Low-cost sensors built for emerging-market farms.","Pricing and design for smaller farms.",
        "Hardware + SaaS","IoT, AI","https://doktar.com","Growing",(5,3,3,4,3,5),3,"soil_sensing",["IoT","AI"],
        "Sells sensors and subscription.","Closest analogue to Indian smallholder sensor model.",
        st="Operating - $8.7M raise reported",fund="$8.7M (reported)",src="https://agfundernews.com/the-week-in-agrifoodtech-climatiq-raises-11-7m-doktar-bags-8-7m-planetary-acquires-libre-foods",**{k:v for k,v in V1.items() if k!='stat'}))
    a(E("Ambrook","Fintech","Agri Finance","United States",None,None,
        "Financial and grant-management software for farms.",
        "Back-office finance tool built for farmers.","Helps small farms find and manage grants and accounting.",
        "SaaS","Software","https://www.ambrook.com","Growing",(5,3,4,3,3,3),3,"farm_fintech",["Software"],
        "Subscription.","FPO accounting and scheme management is an analogue.",
        st="Operating - $30M raise reported",fund="$30M (reported)",src="https://agfundernews.com/agrifood-signals-eatable-adventures-launches-accelerator-ambrook-raises-30m-livekindly-acquires-dalco",**{k:v for k,v in V1.items() if k!='stat'}))
    a(E("Afresh","Food & FoodTech","Food Waste Reduction","United States",None,None,
        "AI that helps grocery stores order the right amount of fresh food.",
        "Cuts grocery food waste with better ordering.","Targets the retail end of the food chain.",
        "B2B SaaS","AI, forecasting","https://www.afresh.com","Growing",(3,4,4,4,4,3),3,"ai_grading",["AI","Supply Chain"],
        "Subscription to retailers.","Modern-trade grocers in India could adopt it.",
        st="Operating - fresh funding reported",src="https://agfundernews.com/agrifood-signals-usda-palantir-deal-fresh-funding-for-afresh-amazons-30m-carbon-credit-deal",**{k:v for k,v in V1.items() if k!='stat'}))
    a(E("Klim","Agriculture","Regenerative Agriculture","United States",None,None,
        "Platform paying farmers to adopt regenerative practices, partnered with Cargill.",
        "Pays farmers for regenerative practices.","Backed by big agri-corporates seeking Scope 3 reductions.",
        "B2B2C","Programme software","https://www.klim.eco","Growing",(5,3,4,4,3,3),2,"carbon_credit",["ClimateTech","Fintech"],
        "Corporates fund incentives.","Corporate-funded regen-ag payments could work in India.",
        st="Operating - partnership with Cargill reported",src="https://agfundernews.com/agrifood-signals-cargill-klim-team-up-starbucks-ditches-impossible-farmland-manager-red-reef-scores-263m",**{k:v for k,v in V1.items() if k!='stat'}))
    a(E("Captain Fresh","Agriculture","Fisheries & Aquaculture","India",2019,"Utkarsh Apoorva (CEO)",
        "B2B marketplace and supply chain for seafood exporters and buyers.",
        "Brings tech to a fragmented seafood supply chain.","End-to-end procurement and processing across coast to export.",
        "B2B marketplace","Supply chain tech","https://www.captainfresh.in","Growing",(5,3,4,4,5,5),2,"agri_marketplace",["Supply Chain","Aquaculture","India-first"],
        "Margin on trading and processing.","Native.",
        st="Operating - $25M raise reported",fund="$25M (reported)",src="https://agfundernews.com/the-week-in-agrifoodtech-captain-fresh-reels-in-25m-trace-genomics-lands-10-5m-new-beef-at-beyond-meat",**{k:v for k,v in V1.items() if k!='stat'}))
    a(E("BigHaat","Agriculture","Agri Inputs","India",None,None,
        "Online platform selling agri inputs and advisory to farmers.",
        "Inputs and advice via app and agri services.","Digital-first input retailing.",
        "B2C marketplace","Mobile app","https://www.bighaat.com","Growing",(5,3,3,4,3,5),2,"agri_marketplace",["Marketplace","India-first"],
        "Margin on inputs.","Native.",
        st="Operating - $10M raise reported",fund="$10M (reported)",src="https://india.entrepreneur.com/?p=93665",**{k:v for k,v in V1.items() if k!='stat'}))
    a(E("AquaExchange","Agriculture","Fisheries & Aquaculture","India",None,None,
        "Aquaculture technology and market-linkage platform for shrimp and fish farmers.",
        "Connects aqua farmers to better inputs and markets.","Tech + commerce stack for aquaculture.",
        "Platform","Data, marketplace","https://aquaexchange.com","Growing",(5,3,4,4,4,5),3,"aqua_tech",["Aquaculture","Fintech","India-first"],
        "Margin on inputs and produce trading.","Native.",
        st="Operating - $8M Series B reported Mar 2026",fund="$8M Series B (Mar 2026)",src="https://yourstory.com/2026/03/aquaexchange-raises-8m-series-round-endiya-partners",**{k:v for k,v in V1.items() if k!='stat'}))
    a(E("Aquapulse","Agriculture","Fisheries & Aquaculture","India",None,None,
        "Aquaculture technology startup backed by NABVENTURES.",
        "Tech for shrimp and fish farmers.","Specialised in aquaculture water/farm intelligence.",
        "Platform","IoT, data","https://aquapulse.in","Early-stage",(5,3,3,4,2,5),3,"aqua_tech",["Aquaculture","India-first"],
        "Subscription and services.","Native.",
        st="Operating - INR 25 Cr Series A reported",fund="INR 25 Cr Series A (reported)",src="https://india.entrepreneur.com/news-and-trends/aquapulse-raises-inr-25-cr-in-series-a-round-led-by/503880",**{k:v for k,v in V1.items() if k!='stat'}))
    a(E("Oceanloop","Agriculture","Fisheries & Aquaculture","Germany",None,None,
        "Land-based recirculating aquaculture farming Europe's first farmed giant grouper.",
        "Warm-water grouper farmed on land in Europe.","Closed-loop land-based fish farm in a cold climate.",
        "B2B/B2C seafood","RAS aquaculture","https://www.oceanloop.com","Early-stage",(4,5,3,4,2,2),2,"aqua_tech",["ClimateTech","Aquaculture"],
        "Sells premium fish.","Land-based aquaculture for inland Indian states is analogous.",
        crazy=True,st="Operating - EUR 38.5M investment reported",fund="EUR 38.5M (reported)",src="https://www.leadersleague.com/en/news/germany-oceanloop-secures-eur38-5-million-investment-to-scale-land-based-aquaculture-technology",**{k:v for k,v in V1.items() if k!='stat'}))
    a(E("Ark (land-based fish farming)","Agriculture","Fisheries & Aquaculture","Japan",None,None,
        "Japanese land-based fish farming startup.",
        "Fish farmed on land with closed water systems.","Closed-loop RAS focus.",
        "B2B/B2C seafood","RAS aquaculture","https://dealroom.co/news/151401-japans-ark-reels-in-8-3m-series-a-for-land-based-fish-farming/","Early-stage",(4,4,3,3,2,2),2,"aqua_tech",["Aquaculture"],
        "Sells farmed fish.","Niche for India.",
        st="Operating - $8.3M Series A reported",fund="$8.3M Series A (reported)",src="https://dealroom.co/news/151401-japans-ark-reels-in-8-3m-series-a-for-land-based-fish-farming/",**{k:v for k,v in V1.items() if k!='stat'}))
    a(E("Wittaya Aqua","Agriculture","Fisheries & Aquaculture","Singapore",None,None,
        "Data-driven AI platform that helps seafood farmers raise production.",
        "AI recommendations for feed and farm management in aquaculture.","Focus on predicting growth and feed efficiency.",
        "SaaS","AI, data","https://wittayaaqua.com","Growing",(5,4,4,4,3,4),4,"aqua_tech",["AI","Aquaculture"],
        "Subscription from farms/feed producers.","Shrimp and fish farmers in India are a direct market.",
        st="Operating - TechCrunch coverage Jul 2024",src="https://techcrunch.com/2024/07/16/wittaya-aquas-data-driven-ai-helps-seafood-farmers-increase-aquaculture-production",**{k:v for k,v in V1.items() if k!='stat'}))

    # ---------------- V2: well-known companies, status to re-verify ----------------
    # Ag / biotech / climate / food
    a(E("Taranis","Agriculture","Precision Agriculture","Israel",2015,"Ofir Schlam",
        "Very-high-resolution aerial imagery and AI to spot crop threats leaf by leaf.","Leaf-level imaging from the air.","Sub-millimetre-level resolution.",
        "SaaS","Aerial imaging, AI","https://www.taranis.com","Growing",(5,4,4,4,4,3),4,"remote_sensing",["AI","Drones"],"Subscription per acre.","Premium crops only."))
    a(E("Semios","Agriculture","Precision Agriculture","Canada",2010,"Michael Gilbert",
        "IoT sensors, pest-mating disruption and data for orchards and vineyards.","Orchard sensors plus pest control in one platform.","Combines hardware, data and pheromone-based pest control.",
        "SaaS + hardware","IoT, AI","https://semios.com","Growing",(5,4,4,4,4,3),3,"soil_sensing",["IoT","Horticulture"],"Subscription per acre.","Good for apples, grapes, nuts."))
    a(E("Hylio","Agriculture","Agri Drones & Aerial Technology","United States",2015,"Arthur Erickson",
        "Autonomous spray drones and swarm drone systems for farms.","Swarm spraying drones.","Multiple drones controlled by one operator.",
        "Hardware","Drones","https://www.hylio.com","Growing",(5,4,3,4,4,3),3,"drone_spray",["Drones","Robotics"],"Sells drones to farmers/applicators.","Swarm approach could help Indian service providers."))
    a(E("Gamaya","Agriculture","Precision Agriculture","Switzerland",None,None,
        "Hyperspectral imaging and AI for crop monitoring, developed in Switzerland, used in Brazil.","Hyperspectral drone imaging for crop health.","Spectral 'fingerprinting' for weeds and diseases.",
        "SaaS","Hyperspectral imaging","https://gamaya.com","Growing",(5,5,3,4,3,3),4,"hyperspectral",["AI","SpaceTech"],"Subscription per hectare.","Sugarcane analogue."))
    a(E("Regrow Ag","Agriculture","Regenerative Agriculture","United States",None,None,
        "Software that measures and verifies regenerative-agriculture outcomes at scale.","Measuring farm carbon and practices from space.","Platform for corporates' sustainability programmes.",
        "SaaS","Remote sensing, models","https://www.regrow.ag","Growing",(5,4,4,4,4,3),4,"carbon_credit",["ClimateTech","SpaceTech","AI"],"Enterprise software.","MRV needs for Indian carbon projects."))
    a(E("NewLeaf Symbiotics","Agriculture","Agri Inputs","United States",2011,"Tom Laurita",
        "Biologicals built on pink-pigmented methylobacteria that support crop growth and yield.","Plant-associated microbes that boost yield.","Strong microbe collection tied to plant physiology.",
        "B2B2C","Microbiology","https://www.newleafsym.com","Growing",(5,4,3,4,3,3),3,"microbiome",["Biotech"],"Sells via retail.","Fits India's biological-input policy push."))
    a(E("Samunnati","Fintech","FPO & Agri Value-chain Finance","India",2014,"Anil Kumar SG",
        "Agri value-chain financing and market linkages for FPOs and farmer groups.","Finance for FPOs and agri-SMEs.","FPO-centred finance and handholding.",
        "Fintech","Fintech, platform","https://www.samunnati.com","Established",(5,3,4,5,5,5),3,"farm_fintech",["Supply Chain","India-first"],"Interest + service fees.","Native."))
    a(E("Tonbo Imaging","Other","DefenceTech","India",2008,"Ankit Mehta",
        "Electro-optic and thermal imaging systems for defence.","India-built night vision and thermal imaging.","High-end sensors rivalling global primes.",
        "B2B/G2B hardware","Thermal imaging, AI","https://www.tonboimaging.com","Established",(0,4,3,4,5,5),0,"hardware",["DefenceTech","Sensors","India-first"],"Sells systems to defence forces.","Native."))
    a(E("ideaForge","Other","DefenceTech","India",2007,"Ankit Mehta, Rahul Singh",
        "Unmanned aerial vehicles for surveillance and mapping; publicly listed in India.","India's UAV pioneer.","Indigenous UAVs for defence and industry.",
        "Hardware","Drones","https://ideaforgetech.com","Established",(1,3,3,4,5,5),0,"drone_spray",["DefenceTech","Drones","India-first"],"Sells UAVs.","Native.",
        st="Listed company - no longer a private startup; included as reference"))
    a(E("Helsing","Other","DefenceTech","Germany",2021,"Torsten Reil, Gundbert Scherf, Niklas Kohler",
        "AI software and drones for defence.","European defence AI champion.","Defence AI rather than hardware only.",
        "B2G","AI, drones","https://helsing.ai","Growing",(0,4,3,4,4,2),0,"hardware",["DefenceTech","AI"],"Government contracts.","Not directly relevant."))
    a(E("Skyroot Aerospace","SpaceTech","Launch Vehicles","India",2018,"Pawan Kumar Chandana, Naga Bharath Daka",
        "Private Indian rocket launch company building small launch vehicles.","India's private launch pioneer.","Carbon-composite, 3D-printed engine approach.",
        "B2B launch services","Rocketry","https://skyroot.in","Growing",(1,5,3,4,3,5),0,"hardware",["SpaceTech","India-first","DeepTech"],"Launch services.","Native."))
    a(E("Agnikul Cosmos","SpaceTech","Launch Vehicles","India",2017,"Srinath Ravichandran, Moin SPM",
        "Indian launch company with a single-piece 3D-printed rocket engine.","3D-printed engine rockets.","Fully 3D-printed engine.",
        "B2B launch services","Rocketry, 3D printing","https://agnikul.in","Growing",(1,5,3,4,3,5),0,"hardware",["SpaceTech","India-first","DeepTech"],"Launch services.","Native."))
    a(E("Isar Aerospace","SpaceTech","Launch Vehicles","Germany",2018,"Daniel Metzler",
        "German small-satellite launch company.","European small-launch startup.","Private European launch capability.",
        "B2B launch services","Rocketry","https://www.isar-aerospace.com","Growing",(1,4,3,4,3,1),0,"hardware",["SpaceTech","DeepTech"],"Launch services.","Not directly relevant."))
    a(E("Qure.ai","Other","HealthTech","India",2016,"Prashant Warier, Pooja Rao",
        "AI that reads X-rays and CT scans to flag diseases like TB and stroke.","AI radiology for low-resource settings.","Built for high-volume, low-resource health systems.",
        "B2B SaaS","AI, imaging","https://www.qure.ai","Established",(0,4,4,5,5,5),0,"hardware",["HealthTech","AI","India-first"],"Per-scan/enterprise.","Native."))
    a(E("Icon (3D-printed homes)","Other","ConstructionTech","United States",2017,"Jason Ballard, Evan Loomis",
        "Large-scale 3D-printed homes and buildings.","Homes printed from concrete-like material.","Faster, lower-waste construction.",
        "B2B/B2C","3D printing, robotics","https://www.iconbuild.com","Growing",(0,5,3,4,3,3),0,"construction_3d",["ConstructionTech","Robotics"],"Construction contracts.","Affordable-housing potential."))
    a(E("Tvasta","Other","ConstructionTech","India",2016,None,
        "3D-printing construction technology incubated at IIT Madras.","Indian 3D-printed buildings.","Locally developed printers and mixes.",
        "B2B","3D printing","https://tvasta.construction","Early-stage",(0,5,3,4,2,5),0,"construction_3d",["ConstructionTech","Robotics","India-first"],"Construction contracts.","Native."))
    # Robotics & DeepTech
    a(E("Figure AI","Robotics","Humanoid Robotics","United States",2022,"Brett Adcock",
        "General-purpose humanoid robots for factories and warehouses.","Humanoid worker robots.","Large-model-driven general-purpose control.",
        "Hardware + software","Humanoid robotics, AI","https://www.figure.ai","Growing",(1,5,3,5,3,2),0,"humanoid",["AI","DeepTech"],"Robot sales/leases.","Not near-term for India."))
    a(E("Agility Robotics","Robotics","Humanoid Robotics","United States",2015,"Damion Shelton",
        "Digit, a bipedal robot for moving totes in warehouses.","A walking robot that works in logistics.","Deployed in commercial warehouses.",
        "RaaS","Humanoid robotics","https://agilityrobotics.com","Growing",(1,5,4,4,4,2),0,"humanoid",["Robotics","Supply Chain"],"Robots-as-a-service.","Warehouses first."))
    a(E("1X Technologies","Robotics","Humanoid Robotics","Norway",2014,"Bernt Oivind Bornich",
        "Humanoid robots (NEO) aimed at home use.","Humanoid for the home.","Consumer-oriented humanoid.",
        "Hardware","Humanoid robotics, AI","https://www.1x.tech","Growing",(1,5,3,4,2,2),0,"humanoid",["AI","Consumer"],"Direct sales.","Not near-term."))
    a(E("Exotec","Robotics","Warehouse Robots","France",2015,"Romain Moulin, Renaud Heitz",
        "Skypod robots that climb shelving to pick warehouse items.","Warehouse robots that climb racks.","3D shelf-climbing robot.",
        "Hardware + software","Robotics","https://www.exotec.com","Established",(1,4,4,4,5,3),0,"autonomy_kit",["Supply Chain"],"System sales.","Warehouse automation for Indian e-commerce."))
    a(E("Addverb Technologies","Robotics","Warehouse Robots","India",2016,"Sangeet Kuumar",
        "Indian warehouse automation and robotics (majority owned by Reliance).","Home-grown warehouse robots.","Full-stack in-house robotics.",
        "Hardware + software","Robotics","https://addverb.com","Established",(1,3,4,4,5,5),0,"autonomy_kit",["Supply Chain","India-first"],"System sales.","Native.",
        st="Operating - majority owned by Reliance; not independent startup"))
    a(E("CynLr","Robotics","Computer Vision & Robotics","India",2019,"Nikhil Ramaswamy, Gokul NA",
        "Vision-based robotic manipulation ('Visual Object Intelligence') to let robots handle unseen objects.","Robots that see and grasp unfamiliar objects.","Vision-first approach.",
        "B2B","Computer vision, robotics","https://www.cynlr.com","Early-stage",(1,5,3,4,2,5),0,"harvest_robot",["AI","DeepTech","India-first"],"Sells robot-vision systems.","Native."))
    a(E("Ati Motors","Robotics","Autonomous Industrial Vehicles","India",2017,"Saurabh Chandra",
        "Autonomous tugger vehicles for factories (Sherpa).","Self-driving vehicles inside Indian factories.","Designed for Indian factory floors.",
        "RaaS","Autonomy","https://www.atimotors.com","Growing",(1,4,4,4,4,5),0,"autonomy_kit",["Supply Chain","India-first"],"Robot subscription.","Native."))
    # Climate / materials / food
    a(E("Climeworks","Climate Tech","Carbon Removal","Switzerland",2009,"Christoph Gebald, Jan Wurzbacher",
        "Direct air capture plants that remove CO2 from the air.","Machines that pull CO2 out of air.","Early commercial DAC.",
        "B2B credits","Direct air capture","https://climeworks.com","Established",(0,5,3,5,4,2),0,"dac",["DeepTech"],"Sells carbon-removal.","Costly for India."))
    a(E("Heirloom","Climate Tech","Carbon Removal","United States",2020,"Shashank Samala, Noah McQueen",
        "Uses limestone to capture CO2 from air.","Limestone-based DAC.","Cheap material cycle.",
        "B2B credits","Direct air capture","https://www.heirloomcarbon.com","Growing",(0,5,3,5,3,3),0,"dac",["DeepTech"],"Sells credits.","Lime-rich India is a good fit."))
    a(E("Notpla","Climate Tech","Sustainable Packaging","United Kingdom",2013,"Pierre Paslier, Rodrigo Garcia Gonzalez",
        "Seaweed-based packaging and edible water pods.","Packaging made from seaweed.","Compostable and even edible.",
        "B2B","Materials science","https://www.notpla.com","Growing",(2,5,3,4,3,4),2,"mycelium",["Aquaculture","Circular Economy"],"Sells packaging.","India's coastline seaweed farming offers feedstock.",crazy=True))
    a(E("Ecovative","Climate Tech","Bio-based Materials","United States",2007,"Eben Bayer, Gavin McIntyre",
        "Mycelium (mushroom roots) grown on agricultural waste to make packaging and materials.","Grow materials from fungus and farm waste.","Mycelium on ag residue.",
        "B2B","Biofabrication","https://ecovative.com","Established",(4,5,3,4,3,4),3,"mycelium",["Biotech","Waste to Wealth"],"Sells materials.","Fits Indian agri-residue.",crazy=True))
    a(E("Carbon Clean","Climate Tech","Carbon Capture","India",2009,"Aniruddha Sharma",
        "Modular industrial carbon-capture units.","Smaller, cheaper carbon capture.","Modular units for industry.",
        "B2B","CCUS","https://www.carbonclean.com","Growing",(0,4,3,4,4,5),0,"dac",["DeepTech","India-first"],"Sells units.","Native."))
    a(E("Vow","Food & FoodTech","Cultivated Meat","Australia",2019,"George Peppou, Tim Noakesmith",
        "Cultivated quail meat grown from cells.","Lab-grown quail on the menu.","Rare, flavour-focused cultivated meat.",
        "B2B/B2C","Cell culture","https://www.vowfood.com","Growing",(3,5,3,4,3,3),3,"cultivated_meat",["Biotech"],"Sells food.","Regulatory path in India unclear.",crazy=True))
    a(E("Aleph Farms","Food & FoodTech","Cultivated Meat","Israel",2017,"Didier Toubia, Neta Lavon",
        "Cultivated beef grown from cells.","Beef without slaughter.","First regulatory approval in Israel.",
        "B2B/B2C","Cell culture","https://aleph-farms.com","Growing",(3,5,3,4,3,3),3,"cultivated_meat",["Biotech"],"Sells food.","Regulatory path unclear.",
        st="Unverified - reported restructuring; re-check"))
    a(E("UPSIDE Foods","Food & FoodTech","Cultivated Meat","United States",2015,"Uma Valeti",
        "Cultivated chicken grown from cells.","Cell-grown chicken.","First US cultivated meat approvals.",
        "B2B/B2C","Cell culture","https://upsidefoods.com","Growing",(3,5,3,4,3,2),3,"cultivated_meat",["Biotech"],"Sells food.","High cost for India.",crazy=True))
    a(E("Mosa Meat","Food & FoodTech","Cultivated Meat","Netherlands",2016,"Maarten Bosch, Mark Post",
        "Cultivated beef pioneered by the creator of the first lab burger.","The scientist behind the first lab burger.","Fat-cell-based approach.",
        "B2B/B2C","Cell culture","https://mosameat.com","Growing",(3,5,3,4,2,2),3,"cultivated_meat",["Biotech"],"Sells food.","Not near-term."))
    a(E("Winnow","Food & FoodTech","Food Waste Reduction","United Kingdom",2013,"Marc Zornes",
        "AI cameras in commercial kitchens that measure and cut food waste.","AI camera over the bin.","Quantifies waste in real time.",
        "B2B SaaS","AI, vision","https://www.winnowsolutions.com","Growing",(2,4,4,4,4,3),3,"ai_grading",["AI","Supply Chain"],"Subscription.","Hotel and canteen chains."))
    a(E("Too Good To Go","Food & FoodTech","Food Waste Reduction","Denmark",2015,None,
        "App that sells surplus food from shops and restaurants at a discount.","Rescue surplus food via an app.","Large consumer network.",
        "B2C marketplace","App","https://www.toogoodtogo.com","Established",(2,3,4,4,5,3),0,"agri_marketplace",["Consumer","Waste Reduction"],"Commission.","Urban India growing."))
    a(E("Miso Robotics","Food & FoodTech","Smart Kitchens","United States",2016,"David Zito, Buck Jordan",
        "Flippy - a robotic kitchen assistant that fries food.","Robot fry cook.","Robotic arm with vision in a restaurant kitchen.",
        "RaaS","Robotics, AI","https://misorobotics.com","Growing",(2,4,4,3,3,3),2,"harvest_robot",["Robotics","AI"],"Robot subscription.","QSR chains."))
    a(E("Chef Robotics","Food & FoodTech","Smart Food Processing","United States",2019,"Rajat Bhageria",
        "Robots that assemble meals in food-production lines.","Robotic meal assembly for food factories.","Learns across lines.",
        "RaaS","Robotics, AI","https://www.chefrobotics.ai","Growing",(2,4,4,4,4,3),3,"harvest_robot",["Robotics","AI"],"Robot subscription.","Large central kitchens."))
    a(E("Better Meat Co","Food & FoodTech","Alternative Proteins","United States",2019,"Paul Shapiro",
        "Mycoprotein ingredient (Rhiza) that can replace part of animal meat.","Fungal protein as a meat blend.","Fermented fungal mycoprotein.",
        "B2B ingredient","Fermentation","https://www.betterforfoods.com","Growing",(3,4,3,4,3,3),3,"precision_ferm",["Biotech"],"Ingredient sales.","Could use Indian agri feedstock."))
    return L
