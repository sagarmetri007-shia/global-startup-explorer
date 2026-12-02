# -*- coding: utf-8 -*-
"""Batch 3 entries. V1 = existence/funding confirmed by a search result on 22 Nov 2026 (source = article);
V2 = real company, official site, status not re-checked."""
D4 = "2026-11-22"

def entries(E):
    L = []; a = L.append
    def v1(*args, **kw):
        kw.setdefault("ver", "V1"); kw.setdefault("stat", "Operating"); kw.setdefault("disc", D4)
        a(E(*args, **kw))
    # ---------------- V1: confirmed by funding/news sources ----------------
    v1("Mitti Labs","Climate Tech","Low-emission Rice & Carbon","India",None,None,
       "Works with rice farmers on practices that cut methane and generates carbon-linked income.",
       "Paid methane cuts in paddy - climate action that farmers get income from.","Focus on rice, India's biggest methane source in farming.",
       "B2B2C - carbon-linked programmes","Agronomy, MRV","https://mittilabs.com","Growing",(5,4,4,5,3,5),3,"carbon_credit",["Agriculture","ClimateTech","India-first"],
       "Sells verified emission reductions; farmers share revenue.","Native; scale depends on MRV cost per acre.",
       st="Operating - $9.5M Series A reported",fund="$9.5M Series A (reported)",src="https://india.entrepreneur.com/business-news/mitti-labs-raises-usd-9-5-mn-series-a")
    v1("KisaanSay","Agriculture","Rural Distribution","India",None,None,
       "Agri-input and rural distribution startup backed by NABVENTURES.",
       "Last-mile distribution for rural India.","Distribution-led model rather than app-only.",
       "B2B2C","Distribution network","https://kisaansay.com","Early-stage",(5,3,3,4,3,5),2,"agri_marketplace",["Marketplace","India-first"],
       "Margin on inputs and services.","Native.",
       st="Operating - INR 34 Cr Series A reported",fund="INR 34 Cr Series A (reported)",src="https://india.entrepreneur.com/?p=95170")
    v1("Balwaan Krishi","Agriculture","Farm Mechanisation","India",None,None,
       "Farm mechanisation platform for Indian farmers.",
       "Access to farm machinery for small farmers.","Mechanisation service for smallholders.",
       "Equipment + services","Mechanisation","https://balwaankrishi.com","Growing",(5,3,3,4,4,5),2,"agri_marketplace",["Robotics","India-first"],
       "Equipment sales/financing and service fees.","Native.",
       st="Operating - INR 100 Cr Series B reported",fund="INR 100 Cr Series B (reported)",src="https://www.outlookbusiness.com/corporate/balwaan-krishi-raises-100-cr-in-series-b-to-expand-farm-mechanisation")
    v1("Agrim","Agriculture","Agri Inputs","India",None,None,
       "B2B platform helping retailers and farmers get seeds, pesticides and other inputs.",
       "Input supply chain for rural retailers.","Serves the retailer rather than selling only to farmers.",
       "B2B marketplace","Platform","https://agrim.in","Growing",(5,3,4,4,4,5),2,"agri_marketplace",["Marketplace","India-first"],
       "Margin on input trade.","Native.",
       st="Operating - $17.3M raise reported Aug 2024",fund="$17.3M (Aug 2024)",src="https://techcrunch.com/2024/08/29/indias-agrim-snags-17-3m-to-help-farmers-get-inputs-like-seeds-and-pesticides-more-easily")
    v1("Provilac Dairy Farms","Agriculture","Dairy Tech","India",None,None,
       "Direct-to-consumer raw milk brand sourced from farms.",
       "Farm-fresh milk delivered to urban homes.","Own-farm sourcing and direct delivery.",
       "B2C subscription","Dairy supply chain","https://provilac.com","Growing",(4,3,4,3,4,5),1,"iot_dairy",["Dairy","Consumer","India-first"],
       "Subscription revenue.","Native.",
       st="Operating - led India's weekly funding roundup",src="https://india.entrepreneur.com/?p=99821")
    v1("StrainX Bioworks","Biotech","Precision Fermentation","India",None,None,
       "Indian biomanufacturing company scaling fermentation for food ingredients.",
       "Building India's fermentation capacity for ingredients.","Local fermentation capability for Indian feedstocks.",
       "B2B ingredients","Precision fermentation","https://strainxbioworks.com","Early-stage",(3,5,4,4,2,5),4,"precision_ferm",["Food & FoodTech","India-first","DeepTech"],
       "Sells fermented ingredients.","Native.",
       crazy=True,st="Operating - $13M raise reported",fund="$13M (reported)",src="https://agfundernews.com/strainx-bioworks-nets-13m-to-scale-biomanufacturing-platform-india-is-going-to-be-the-fermentation-capital-of-the-world")
    v1("Melt&Marble","Food & FoodTech","Precision Fermentation","Sweden",None,None,
       "Makes animal-free fats through precision fermentation for food and personal care.",
       "Designer fats without animals or palm.","Fermentation designed specifically for fat molecules.",
       "B2B ingredients","Precision fermentation","https://www.meltandmarble.com","Early-stage",(3,5,3,4,2,3),3,"precision_ferm",["Biotech"],
       "Sells ingredient to food and cosmetics firms.","Palm-oil-heavy India could use alternative fats.",
       st="Operating - Series A reported",fund="~$8.6M Series A (reported)",src="https://www.foodengineeringmag.com/articles/103447-melt-and-marble-raises-86m-in-series-a-funding-round")
    v1("Cultivated Biosciences","Food & FoodTech","Alternative Dairy","Switzerland",None,None,
       "'Yeast cream' - a dairy-alternative ingredient made from yeast.",
       "Creamy texture from yeast instead of cows.","Whole-cell yeast rather than isolated proteins.",
       "B2B ingredient","Yeast fermentation","https://www.cultivatedbiosciences.com","Early-stage",(3,5,3,4,2,3),3,"precision_ferm",["Biotech"],
       "Sells ingredient to dairy-alternative makers.","India dairy is vast - partner not threat.",
       st="Operating - $5M seed reported",fund="$5M seed (reported)",src="https://agfundernews.com/cultivated-biosciences-raises-5m-seed-round-to-expand-yeast-cream-platform-for-alt-dairy")
    v1("Pow.bio","Biotech","Industrial Biotechnology","United States",None,None,
       "Continuous fermentation platform that lowers the cost of producing animal-free ingredients.",
       "Makes fermentation cheaper by running it continuously.","Continuous rather than batch process.",
       "B2B platform","Fermentation","https://www.pow.bio","Early-stage",(2,5,3,4,2,3),3,"precision_ferm",["Food & FoodTech","DeepTech"],
       "Sells process and ingredients.","Lower-cost fermentation helps India's biomanufacturing.",
       st="Operating - $9.5M raise reported",fund="$9.5M (reported)",src="https://vegconomist.com/investments-finance/pow-bio-9-5-m-reduce-high-costs-animal-free-ingredients/")
    v1("Vitara","Agriculture","Smallholder Supply Chain","Ghana",None,None,
       "Digitises the shea supply chain for women farmers.",
       "Traceable shea sourcing that pays women collectors directly.","Digital layer on a women-led tree-crop supply chain.",
       "B2B platform","Mobile, traceability","https://dealroom.co/news/166348-ghana-s-vitara-raises-1-8m-to-digitise-shea-supply-chain-for-women-farme","Early-stage",(5,3,3,4,2,4),3,"agri_marketplace",["Supply Chain","Africa"],
       "Margin on traded shea.","Similar to minor-forest-produce SHGs in India.",
       st="Operating - $1.8M raise reported",fund="$1.8M (reported)",src="https://dealroom.co/news/166348-ghana-s-vitara-raises-1-8m-to-digitise-shea-supply-chain-for-women-farme")
    v1("Farm to Feed","Food & FoodTech","Food Waste Reduction","Kenya",None,None,
       "Gives imperfect farm produce a market instead of it being wasted.",
       "Buys 'ugly' produce and turns it into products.","Food-loss recovery at source.",
       "B2B","Supply chain","https://techcabal.com/2025/11/03/kenyas-farm-to-feed-raises-1-5-million/","Early-stage",(5,3,3,4,3,5),2,"agri_marketplace",["Supply Chain","Waste Reduction","Africa"],
       "Margin on processed produce.","Fits India's reject-grade produce problem.",
       st="Operating - $1.5M raise reported Nov 2025",fund="$1.5M (Nov 2025)",src="https://techcabal.com/2025/11/03/kenyas-farm-to-feed-raises-1-5-million/")
    v1("Shamba Pride","Agriculture","Farmer Advisory & Data","Kenya",None,None,
       "Kenyan agtech platform for smallholder farmers.",
       "Services and inputs for Kenyan smallholders.","Local-language and community-based model.",
       "Platform","Mobile","https://techcrunch.com/?p=2654952","Early-stage",(5,3,3,4,3,5),2,"farm_fintech",["Africa"],
       "Margin and service fees.","Comparable to Indian agri-platforms.",
       st="Operating - $3.7M pre-Series A reported",fund="$3.7M pre-Series A (reported)",src="https://techcrunch.com/?p=2654952")
    v1("farm-ng","Agriculture","Agri Robotics & Automation","United States",None,None,
       "Amiga - a small modular electric robot platform for small and mid-size farms.",
       "A small, affordable, modular farm robot.","Open platform for small farms rather than large fleets.",
       "Hardware","Robotics, AI","https://farm-ng.com","Growing",(5,4,4,4,3,4),4,"autonomy_kit",["Robotics","AI","ClimateTech"],
       "Sells robots and attachments.","Small-farm focus is the closest design match to Indian holdings.",
       st="Operating - $10M Series A reported",fund="$10M Series A (reported)",src="https://agfundernews.com/california-based-farm-ng-bags-10m-to-bring-autonomy-and-robotics-to-smaller-scale-growers")
    v1("Four Growers","Agriculture","Agri Robotics & Automation","United States",None,None,
       "Robot that harvests tomatoes in greenhouses.",
       "Autonomous greenhouse tomato harvesting.","Harvest plus yield-prediction data from the same robot.",
       "RaaS/hardware","Robotics, AI","https://fourgrowers.com","Growing",(5,4,3,4,3,3),4,"harvest_robot",["Robotics","AI"],
       "Sells/leases robots.","Greenhouse tomato growers near Indian metros.",
       st="Operating - $9M raise reported",fund="$9M (reported)",src="https://www.thepacker.com/news/packer-tech/four-growers-secures-9m-scale-production-harvesting-robot")
    v1("Agreenculture","Agriculture","Agri Robotics & Automation","France",None,None,
       "Autonomy for agricultural machinery in France.",
       "Autonomy kit for farm vehicles.","European tractor-agnostic autonomy.",
       "Hardware + software","Autonomy","https://www.agreenculture.fr","Early-stage",(5,4,3,4,2,3),3,"autonomy_kit",["Robotics","AI"],
       "Sells autonomy systems.","Retrofit logic applies to India.",
       st="Operating - $7M raise reported",fund="$7M (reported)",src="https://agfundernews.com/breaking-frances-agreenculture-eyes-expansion-for-ag-autonomy-with-7-million-raise")
    v1("Applied Carbon","Climate Tech","Carbon Removal","United States",None,None,
       "Farm robot that turns plant waste into biochar in the field.",
       "Makes biochar on-farm from crop residue.","Mobile biochar-making machine instead of a fixed plant.",
       "B2B carbon-removal credits","Pyrolysis, robotics","https://www.appliedcarbon.com","Growing",(5,5,4,4,3,4),4,"biochar_cdr",["Robotics","Waste to Wealth","Agriculture"],
       "Sells carbon-removal credits.","Perfect for Indian crop-residue burning problem.",
       crazy=True,st="Operating - $21.5M Series A reported",fund="$21.5M Series A (reported)",src="https://agfundernews.com/applied-carbon-rakes-in-21-5m-series-a-to-sequester-carbon-at-scale-via-biochar")
    v1("Cotierra","Climate Tech","Carbon Removal","Switzerland",None,None,
       "Decentralised biochar technology for tropical agriculture (Swiss-Colombian).",
       "Small-scale biochar units for tropical farms.","Decentralised rather than centralised plants.",
       "B2B credits + product","Biochar","https://tech.eu/2026/09/29/cotierra-raises-3m-to-scale-decentralised-biochar-across-tropical-agriculture//","Early-stage",(5,4,3,4,2,4),3,"biochar_cdr",["Waste to Wealth","Agriculture"],
       "Biochar and credit sales.","Tropical smallholder setting similar to India.",
       st="Operating - $3M raise reported Sept 2026",fund="$3M (Sept 2026)",src="https://tech.eu/2026/09/29/cotierra-raises-3m-to-scale-decentralised-biochar-across-tropical-agriculture//")
    v1("Terraton","Climate Tech","Carbon Removal","Kenya",None,None,
       "Factory-based biochar carbon removal in Africa.",
       "Biochar plants turning farm biomass into credits.","African-built biochar developer.",
       "B2B credits","Biochar","https://carbonherald.com/terraton-secures-11-5m-to-scale-biochar-carbon-removal-in-africa/","Early-stage",(4,4,3,4,2,4),3,"biochar_cdr",["Waste to Wealth","Agriculture"],
       "Sells carbon-removal credits.","Factory model comparable to Indian biomass clusters.",
       st="Operating - $11.5M raise reported",fund="$11.5M (reported)",src="https://carbonherald.com/terraton-secures-11-5m-to-scale-biochar-carbon-removal-in-africa/")

    # ---------------- V2: real companies; status to re-verify ----------------
    a(E("Verdant Robotics","Agriculture","Agri Robotics & Automation","United States",None,None,
        "Multi-action robotic implement that thins, weeds and sprays specialty crops with precision.","Many actions in one pass over the field.","Combines vision, spraying and robotics.",
        "Hardware / service","Robotics, AI","https://www.verdantrobotics.com","Growing",(5,4,4,4,3,2),4,"see_spray",["Robotics","AI"],"Sells/leases implements.","High-value horticulture.",disc=D4))
    a(E("Burro","Agriculture","Agri Robotics & Automation","United States",None,None,
        "Autonomous carrier robots that follow workers and haul harvested crates in orchards and nurseries.","A robot mule for farm labour.","Follow-me autonomy that supports human pickers.",
        "RaaS","Robotics","https://burro.ai","Growing",(5,3,4,4,4,4),3,"autonomy_kit",["Robotics"],"Subscription per robot.","Strong fit for Indian horticulture labour.",disc=D4))
    a(E("BeeHero","Agriculture","Precision Pollination","Israel",2017,"Omer Davidi",
        "Sensors in beehives plus pollination-as-a-service for almond, avocado and other crops.","Smart beehives that optimise pollination.","Treats bees as a data-driven service.",
        "Service","IoT, AI","https://www.beehero.io","Growing",(5,5,4,4,3,3),4,"pollination",["IoT","AI"],"Per-acre pollination fee.","Relevant to horticulture pollination gaps.",crazy=True,disc=D4))
    a(E("Ceres Imaging","Agriculture","Precision Agriculture","United States",None,None,
        "Aerial and satellite imagery analytics for irrigation and crop-health decisions.","Seeing water stress from the air.","Combines thermal and multispectral imaging.",
        "SaaS","Remote sensing","https://www.ceresimaging.net","Growing",(5,3,4,4,3,3),3,"remote_sensing",["AI","SpaceTech"],"Subscription per acre.","Orchard use-case.",disc=D4))
    a(E("Lithos Carbon","Climate Tech","Carbon Removal","United States",None,None,
        "Enhanced rock weathering: spreads crushed basalt on farms to capture CO2.","Farmers get a free soil amendment and carbon income.","Works with farmers on large-scale rock weathering.",
        "B2B credits","Geochemistry","https://lithoscarbon.com","Growing",(5,4,4,4,3,3),3,"enhanced_weathering",["Agriculture","ClimateTech"],"Sells credits.","Basalt-rich Deccan soils.",disc=D4))
    a(E("Provivi","Agriculture","Biological Crop Protection","United States",None,None,
        "Pheromone-based pest control made through fermentation, replacing broad insecticides.","Pest control by confusing insects with their own scent.","Low-cost pheromone production via fermentation.",
        "B2B2C","Synthetic biology","https://www.provivi.com","Growing",(5,5,3,4,3,4),4,"biologicals",["Biotech","SyntheticBio"],"Sells products via distributors.","Pheromone traps are used in Indian cotton and vegetables.",disc=D4))
    a(E("Gramophone","Agriculture","Agri Inputs","India",2016,None,
        "Agri-input and advisory platform for farmers in central India.","Inputs and advice via an app and rural network.","Regional focus.",
        "B2C platform","Mobile","https://www.gramophone.in","Growing",(5,3,3,4,3,5),2,"agri_marketplace",["Marketplace","India-first"],"Margin on inputs.","Native.",disc=D4))
    a(E("FarMart","Agriculture","B2B Agri Marketplace","India",2016,None,
        "B2B platform for trading grains and agri commodities.","Digital trading of staples.","Connects processors to farmers and FPOs.",
        "B2B marketplace","Platform","https://www.farmart.co","Growing",(5,3,4,4,4,5),2,"agri_marketplace",["Supply Chain","India-first"],"Margin on trades.","Native.",disc=D4))
    a(E("Bijak","Agriculture","B2B Agri Marketplace","India",None,None,
        "Digital agri-commodity trading platform linking traders, mandis and buyers.","Digitised mandi trading.","Focus on trader-side digitisation.",
        "B2B marketplace","Platform","https://www.bijak.in","Growing",(5,3,4,4,4,5),2,"agri_marketplace",["Supply Chain","India-first"],"Transaction fee.","Native.",disc=D4))
    a(E("VeGrow","Agriculture","Farm-to-Retail Supply Chain","India",None,None,
        "Fresh-produce sourcing for retailers and food businesses.","Farm-to-retailer produce sourcing.","Tech-enabled aggregation.",
        "B2B","Supply chain","https://vegrow.in","Growing",(5,3,3,4,3,5),2,"agri_marketplace",["Supply Chain","India-first"],"Margin on trade.","Native.",disc=D4))
    a(E("GalaxEye","SpaceTech","Satellite-based Farm Intelligence","India",None,None,
        "Indian space startup building satellites with synthetic-aperture radar and optical imaging for earth observation.","Radar that sees through clouds - useful in the monsoon.","SAR+optical fusion from a single satellite.",
        "Satellite data","SAR, optical","https://galaxeye.space","Early-stage",(4,5,3,4,2,5),4,"remote_sensing",["Agriculture","DeepTech","India-first"],"Sells imagery/analytics.","Cloud-penetrating radar fits kharif monitoring.",disc=D4))
    a(E("Dhruva Space","SpaceTech","Satellite Platforms","India",2012,None,
        "Indian company building satellites, ground stations and space systems.","Full-stack small-satellite supplier.","Builds satellites, payloads and ground infrastructure.",
        "B2B/B2G","Satellites","https://dhruvaspace.com","Growing",(2,4,3,4,4,5),0,"hardware",["DeepTech","India-first"],"Sells systems/services.","Native.",disc=D4))
    return L
