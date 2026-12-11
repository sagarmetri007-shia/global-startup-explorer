# -*- coding: utf-8 -*-
"""Batch 13 (12 Dec 2026). V2 = headline facts from one article read each."""
D = "2026-12-12"
TNW1 = "https://thenextweb.com/news/open-cosmos-300m-satellite-manufacturing-europe"
TNW2 = "https://thenextweb.com/news/swissto12-70m-series-c-sovereign-space-infrastructure"
AGF = "https://agfundernews.com/agrifood-signals-yield-energy-launches-farm-based-grid-platform-new-500m-farmland-fund"

def entries(E):
    L = []; a = L.append
    def v2(*args, **kw):
        kw["ver"] = "V2"; kw.setdefault("disc", D); a(E(*args, **kw))
    v2("Open Cosmos","SpaceTech","Earth Observation","United Kingdom",2015,"Rafel Jorda Siquier",
       "Designs, builds and operates satellite missions for communications, Earth observation and real-time intelligence; raised EUR 300M in Sept 2026.",
       "Full-stack: builds and runs its own satellites and data products.","Not stated in the source.","B2B / government","Satellites and data platforms (OpenOrbit, DataCosmos)","https://www.open-cosmos.com","Scaling",(4,4,4,5,5,4),4,"hardware",["Earth observation","Satellites"],
       "Not stated.","Earth-observation data suits crop monitoring and insurance in India.",
       fund="EUR 300M led by Lightrock (Sept 2026)",src=TNW1,st="Founder/CEO named: Rafel Jorda Siquier. HQ Harwell, Oxfordshire.")
    v2("SWISSto12","SpaceTech","Satellite Hardware","Switzerland",2011,"Emile de Rijk",
       "Makes HummingSat, a compact geostationary satellite about a tenth the size of a normal one, plus 3D-printed radio-frequency payloads.",
       "Small geostationary satellites and 3D-printed RF hardware.","Not stated in the source.","B2B / government","3D-printed RF hardware","https://www.swissto12.com","Scaling",(3,4,4,4,5,3),3,"hardware",["Satellites","3D printing"],
       "Not stated.","Cheaper geostationary satellites could lower rural-connectivity costs.",
       fund="$70M Series C (July 2026); investors not disclosed",src=TNW2,st="EPFL spin-out; founder/CEO Emile de Rijk.")
    v2("MYCOPHYTO","Biotech","Mycelium Scale-up","France",None,None,
       "Mycelium and fungal industrial scale-up company; raised a EUR 16M Series A.",
       "Not stated in the source.","Not stated in the source.","B2B","Fungal fermentation","","Growing",(4,4,3,4,3,3),3,"hardware",["Mycelium","Fermentation"],
       "Not stated.","Fungal materials and ingredients could use Indian farm residues.",
       fund="EUR 16M Series A (Jan 2026); investors not stated",src=AGF)
    v2("Octarine Bio","Biotech","Bio-based Colours","Denmark",None,None,
       "Sustainable colour platform; added EUR 5M to its Series A.",
       "Bio-based colours as a sustainable alternative.","Not stated in the source.","B2B","Bio-based colour production","","Growing",(3,4,3,3,3,3),3,"hardware",["Colours","Bio-based"],
       "Not stated.","Natural colours link to Indian textile and food industries.",
       fund="EUR 5M added to Series A (Jan 2026)",src=AGF)
    v2("Maia Farms","Food & FoodTech","Mycelium Foods","Canada",None,None,
       "Mushroom and mycelium ingredient maker; raised $2.7M.",
       "Mycelium-based ingredients.","Not stated in the source.","B2B / B2C","Mycelium fermentation","","Early-stage",(4,4,3,3,2,3),3,"hardware",["Mycelium","Alt-protein"],
       "Not stated.","Mycoprotein could use Indian agri by-products as feedstock.",
       fund="$2.7M (Jan 2026)",src=AGF)
    v2("NPHarvest","Agriculture","Waste to Fertiliser","Finland",None,None,
       "Turns waste streams into fertiliser; received EUR 1.2M from Business Finland, a public funding agency.",
       "Nutrient recovery from waste into fertiliser.","Not stated in the source.","B2B","Nutrient recovery","","Early-stage",(5,4,3,4,2,4),4,"hardware",["Fertiliser","Circular"],
       "Not stated.","Recovered nutrients could reduce India's fertiliser import bill.",
       fund="EUR 1.2M from Business Finland (Jan 2026)",src=AGF)
    v2("Innocent Meat","Food & FoodTech","Cultivated Meat","Germany",None,None,
       "Automated cell-based meat platform; raised EUR 6M.",
       "Automation of cell-based meat production.","Not stated in the source.","B2B","Cultivated meat automation","","Early-stage",(3,4,3,3,2,2),2,"hardware",["Cultivated meat"],
       "Not stated.","Limited near-term fit given India's regulation and diet mix.",
       fund="EUR 6M (Jan 2026)",src=AGF)
    v2("Yield Energy","Climate Tech","Farm Energy Grid","United States",None,None,
       "Launched a farm-based grid-flexibility platform that lets farms help balance the power grid.",
       "Turns farm electricity loads into grid flexibility.","Not stated in the source.","B2B","Grid-flexibility software","","Early-stage",(4,4,3,4,2,3),3,"hardware",["Energy","Farm"],
       "Not stated.","Relevant to solar-pump and cold-storage clusters in India.",
       fund="No funding stated",src=AGF)
    return L
