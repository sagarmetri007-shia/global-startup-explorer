# -*- coding: utf-8 -*-
"""Batch 4. V1 = news/funding confirmed with a dated 2025-26 source in search results (22 Nov 2026).
V2 = real company (article or official site found) but current status not re-checked."""
D5 = "2026-11-22"

def entries(E):
    L = []; a = L.append
    def mk(ver):
        def f(*args, **kw):
            kw["ver"] = ver; kw.setdefault("disc", D5)
            if ver == "V1": kw.setdefault("stat", "Operating")
            a(E(*args, **kw))
        return f
    v1, v2 = mk("V1"), mk("V2")
    # ---------------- V1 ----------------
    v1("Halter","Agriculture","Livestock Technology","New Zealand",2016,"Craig Piggott",
       "Solar-powered smart collars that let farmers move cattle with virtual fences from a phone.",
       "A cow collar that replaces physical fences and herding.","Uses sound/vibration cues to steer cattle - fencing becomes software.",
       "Hardware + subscription","IoT, AI, solar","https://halterhq.com","Established",(5,5,5,5,5,3),4,"iot_dairy",["IoT","AI","Livestock"],
       "Per-cow subscription on collars.","Dairy and cattle pastoralism in India differ, but virtual herding for rangeland is an idea to study.",
       crazy=True,st="Operating - Series E reported Mar 2026; media report ~$2B valuation",fund="$220M reported (Inc.); Series E Mar 2026",src="https://thenextweb.com/news/halter-series-e-virtual-fencing-cattle")
    v1("Breedr","Agriculture","Livestock Technology","United Kingdom",None,None,
       "Digital record and data platform for every cow in the beef supply chain.",
       "A digital record for each animal from farm to plate.","Connects farmers, processors and finance through data.",
       "SaaS / marketplace","Software, data","https://www.breedr.co","Growing",(5,3,4,4,4,3),3,"iot_dairy",["Supply Chain","Livestock"],
       "Subscription and transaction fees.","Livestock traceability is a growing need in India's export meat and dairy chains.",
       st="Operating - $27M raise reported Aug 2026",fund="$27M (Aug 2026)",src="https://www.axios.com/2026/08/26/cattle-beef-breedr-27-million")
    v1("Verdi","Agriculture","Precision Irrigation","Canada",None,None,
       "Retrofit automation for ageing irrigation infrastructure so farmers can control water remotely.",
       "Turns old irrigation pumps and valves into smart ones.","Retrofit rather than replace equipment.",
       "Hardware + SaaS","IoT, automation","https://www.verdi.ag","Early-stage",(5,3,4,4,3,4),3,"soil_sensing",["IoT","Water"],
       "Sells hardware and subscription.","Retrofit smart-pump controls suit India's millions of electric/diesel pumps.",
       st="Operating - $4.7M raise reported (2025)",fund="$4.7M (2025)",src="https://www.geekwire.com/2025/b-c-startup-verdi-secures-4-7m-for-irrigation-technology-amidst-ag-tech-funding-slowdown/")
    v1("Vereda","Agriculture","Agri Inputs","Brazil",None,None,
       "Platform that cuts out middlemen in farm-input purchasing for Brazilian farmers.",
       "Farm inputs directly from manufacturers.","Removes layers of distributors to lower input cost.",
       "B2B marketplace","Platform","https://dealroom.co/news/169362-brazils-vereda-raises-5-46m-to-cut-out-farm-input-middlemen/","Early-stage",(5,3,4,4,2,4),2,"agri_marketplace",["Marketplace","Brazil"],
       "Margin / fees on input transactions.","Similar to Indian input B2B platforms (Agrim, DeHaat).",
       st="Operating - $5.46M raise reported",fund="$5.46M (reported)",src="https://dealroom.co/news/169362-brazils-vereda-raises-5-46m-to-cut-out-farm-input-middlemen/")
    v1("Plantible Foods","Food & FoodTech","Alternative Proteins","United States",None,None,
       "Grows duckweed (lemna) in tanks and extracts RuBisCO, a protein for foods.",
       "Protein from a tiny water plant - fast growth, little land.","RuBisCO extraction from aquatic plants for functional proteins.",
       "B2B ingredient","Aquaculture of plants, extraction","https://www.plantible.com","Growing",(4,5,3,4,3,3),3,"precision_ferm",["Biotech","Agriculture"],
       "Sells protein ingredient to food firms.","Duckweed grows in Indian ponds; potential local protein.",
       crazy=True,st="Operating - $35M raise reported Aug 2026",fund="$35M debt+equity (Aug 2026)",src="https://agfundernews.com/plantible-raises-35m-in-debt-equity-to-increase-rubisco-protein-production-fivefold")
    v1("Resurrect Bio","Agriculture","Biological Crop Protection","United Kingdom",None,None,
       "Plant-defence technology from The Sainsbury Laboratory that helps crops resist diseases.",
       "Helps plants defend themselves rather than spraying chemicals.","Rebuilds ancient disease-resistance traits in modern crops.",
       "B2B licensing","Plant immunity, biotech","https://www.resurrect.bio","Early-stage",(5,5,3,5,2,4),4,"biologicals",["Biotech","Gene Editing"],
       "Licences technology to crop-protection firms.","Disease resistance in wheat/rice is directly relevant.",
       crazy=True,st="Operating - Series A led by Corteva reported (2026)",fund="Series A expanded to $10.3M",src="https://agfundernews.com/resurrect-bio-expands-series-a-to-10-3m-to-scale-tech-helping-plants-to-defend-themselves")
    v1("Rize","Climate Tech","Low-emission Rice & Carbon","Singapore",None,None,
       "Network that helps rice farmers in Vietnam and Indonesia cut emissions with water-saving practices and sells carbon credits.",
       "Paddy farmers paid for methane cuts.","Builds a farmer-facing network and technology for alternate wetting and drying.",
       "B2B2C - carbon + services","Agronomy, MRV","https://www.rize.ag","Growing",(5,4,4,5,4,5),3,"carbon_credit",["Agriculture","ClimateTech"],
       "Carbon credits and service fees; farmers share income.","Reported to be eyeing India entry - direct competitor/benchmark for Mitti Labs.",
       st="Operating - $31M Series B reported",fund="$31M Series B (reported)",src="https://dealroom.co/news/139275-rice-decarboniser-rize-raises-31m-series-b-eyes-india-entry/")
    # ---------------- V2 (article/site found; status not re-checked) ----------------
    v2("SupPlant","Agriculture","Precision Irrigation","Israel",None,None,
       "Irrigation guided by sensors on the plant itself rather than the soil.",
       "Water when the plant itself says it is thirsty.","Plant-based sensing for irrigation decisions.",
       "Hardware + SaaS","Plant sensors, AI","https://www.supplant.me","Growing",(5,4,4,4,3,4),3,"soil_sensing",["IoT","AI","Water"],
       "Subscription per hectare.","Water-scarce Indian states and drip systems.",
       st="Reported raise of $27M; status not re-checked",src="https://thewaternetwork.com/article-FfV/supplant-raises-27m-to-bring-irrigation-tech-to-climate-embattled-farmers-be5dOIP4eZiYTxwyzDfYaQ")
    v2("Treetoscope","Agriculture","Precision Irrigation","Israel",None,None,
       "Smart drip irrigation for trees and orchards.",
       "Tree-level drip control.","Seed-funded irrigation technology for orchards.",
       "Hardware + SaaS","IoT, irrigation","https://www.greenprophet.com/?p=140001","Early-stage",(5,3,3,4,2,4),3,"soil_sensing",["IoT","Water","Horticulture"],
       "Hardware + subscription.","Drip-heavy Indian horticulture is a natural fit.",
       st="Reported $7M seed; status not re-checked",src="https://www.greenprophet.com/?p=140001")
    v2("Kilimo","Agriculture","Precision Irrigation","Argentina",None,None,
       "Helps farmers save water and earns water-savings credits.",
       "Gets paid for saving water.","Turns irrigation savings into sellable water credits.",
       "B2B2C","Data, credits","https://kilimo.com","Growing",(5,5,4,4,3,4),3,"carbon_credit",["Water","Fintech"],
       "Subscription plus credit revenue.","Canal-irrigated Indian states are the relevant market.",
       st="Reported 2024; status not re-checked",src="https://techcrunch.com/2024/06/18/kilimo-helps-farmers-save-water-and-get-paid-for-it")
    v2("DeepAgro","Agriculture","Precision Spraying","Argentina",None,None,
       "AI vision that detects weeds and sprays only the weed - a see-and-spray system.",
       "Herbicide only where the weed is.","Low-cost retrofit for existing sprayers.",
       "Hardware + service","Computer vision","https://www.deepagro.com","Growing",(5,4,4,4,3,4),4,"see_spray",["AI","Robotics"],
       "Sells/leases systems.","Competes with Niqo - retrofit spraying for Indian tractors.",
       st="Reported raise for Brazil expansion; status not re-checked",src="https://agfeed.com.br/agtech/com-grande-fundo-brasileiro-argentina-deepagro-levanta-r-155-milhoes-para-expansao-no-brasil/")
    v2("eRural","Agriculture","Livestock Marketplace","Brazil",None,None,
       "Livestock marketplace and data tools for Brazilian ranchers.",
       "Buy and sell cattle digitally.","Marketplace for a traditionally offline trade.",
       "Marketplace","Platform","https://dealroom.co/news/133934-brazilian-livestock-marketplace-erural-raises-r-5m-from-lighthouse/","Early-stage",(5,3,3,3,3,4),2,"agri_marketplace",["Marketplace","Livestock"],
       "Transaction fees.","Similar to Indian livestock haat digitisation.",
       st="Reported raise; status not re-checked",src="https://dealroom.co/news/133934-brazilian-livestock-marketplace-erural-raises-r-5m-from-lighthouse/")
    v2("Elevarm","Agriculture","Horticulture","Indonesia",None,None,
       "Horticulture solutions and market access for Indonesian farmers.",
       "Raises horticulture yields and links farmers to buyers.","Combines inputs, advice and offtake for fruit and vegetable farmers.",
       "Platform","Platform","https://kr-asia.com/deals-in-brief-intudo-leads-elevarms-pre-series-a-round-shoppable-secures-seed-investment-three-malaysian-firms-raise-funding-and-more","Early-stage",(5,3,3,4,2,5),2,"agri_marketplace",["Horticulture","Supply Chain"],
       "Margin on inputs and produce.","Comparable to Indian horticulture platforms.",
       st="Reported $4.25M pre-Series A; status not re-checked",src="https://kr-asia.com/deals-in-brief-intudo-leads-elevarms-pre-series-a-round-shoppable-secures-seed-investment-three-malaysian-firms-raise-funding-and-more")
    v2("Brevel","Food & FoodTech","Alternative Proteins","Israel",None,None,
       "Microalgae protein produced in an energy-efficient process.",
       "Neutral-tasting algae protein at scale.","Grows algae in the dark on sugars rather than in sunlit ponds.",
       "B2B ingredient","Microalgae fermentation","https://www.brevel.co","Early-stage",(3,5,3,4,2,3),3,"precision_ferm",["Biotech"],
       "Sells protein ingredient.","India's sugar sector offers feedstock.",
       crazy=True,st="Reported $25M raise; status not re-checked",src="https://www.nutritioninsight.com/news/brevel-raises-25m-microalgae-protein-market-expansion.html")
    v2("Phytoform","Agriculture","Plant Genetics","United Kingdom",None,None,
       "Genome-editing platform to improve crop resilience.",
       "AI-guided genome edits to boost crop resilience.","Computational design of edits.",
       "B2B licensing","Gene editing, AI","https://www.phytoform.com","Early-stage",(5,5,3,4,2,3),4,"gene_edit",["Biotech","AI"],
       "Licensing.","Heat/drought-tolerant crops matter for India.",
       st="Reported $5.7M raise; status not re-checked",src="https://agfundernews.com/phytoform-bags-5-7m-to-boost-crop-resilience-through-genome-edits")
    # official-site V2 (well-known)
    v2("Nitricity","Agriculture","Alternative Fertilizers","United States",2019,"Nico Pinkowski",
       "Makes nitrogen fertiliser from air and renewable electricity on or near the farm.",
       "Fertiliser from air + electricity - no natural gas.","Plasma-based nitrogen fixation that can be decentralised.",
       "B2B2C","Electro-chemistry","https://www.nitricity.com","Early-stage",(5,5,4,5,2,5),3,"synbio",["ClimateTech","DeepTech"],
       "Sells fertiliser and systems.","India imports fertiliser/gas; on-site green fertiliser is strategically relevant.",
       crazy=True,disc=D5)
    v2("Sound Agriculture","Agriculture","Biostimulants","United States",None,None,
       "Small-molecule biostimulants (e.g. Source) that help crops use fertiliser more efficiently.",
       "Boosts nutrient uptake with a small molecule.","Chemistry from the plant's signalling pathways.",
       "B2B2C","Chemistry, data","https://www.sound.ag","Growing",(5,4,3,4,4,4),3,"biologicals",["Biotech"],
       "Product sales via retail.","Fertiliser efficiency fits India's NUE goals.",disc=D5)
    v2("Kula Bio","Agriculture","Biofertilizers","United States",None,None,
       "Nitrogen-producing microbes (bio-nitrogen) for row crops.",
       "Microbial nitrogen supply for corn and other crops.","Fermentation-made microbial product.",
       "B2B2C","Microbiology","https://kulabio.com","Early-stage",(5,5,3,4,3,4),4,"microbial_n",["Biotech"],
       "Product sales.","Rival to Pivot Bio; study for Indian N-fixers.",disc=D5)
    v2("Gotham Greens","Agriculture","Vertical Farming & Hydroponics","United States",2009,"Viraj Puri",
       "Rooftop and high-tech greenhouses growing greens for city retailers.",
       "Urban greenhouse produce with a retail brand.","Rooftop greenhouses near customers.",
       "B2C/B2B brand","Controlled-environment agriculture","https://www.gothamgreens.com","Established",(5,3,4,3,5,2),2,"vertical_farm",["ClimateTech","Consumer"],
       "Sells branded produce to retailers.","Premium greens for metros.",disc=D5)
    v2("Brightseed","Biotech","Bioactive Discovery","United States",2017,"Sofia Elizondo, Jim Flatt",
       "AI platform that discovers health-promoting bioactive compounds hidden in plants.",
       "AI finds plant compounds with health benefits.","Forager AI maps plant chemistry.",
       "B2B","AI, plant chemistry","https://brightseed.com","Growing",(4,5,3,4,3,3),4,"synbio",["AI","Food & FoodTech"],
       "Licensing/partnerships.","Indian spices and herbs are a data goldmine.",crazy=True,disc=D5)
    v2("Moolec Science","Biotech","Molecular Farming","Luxembourg",None,None,
       "Uses plants as factories to make animal-type proteins ('molecular farming').",
       "Soy plants that make animal proteins.","Gene-edited crops used as production hosts.",
       "B2B","Molecular farming","https://moolecscience.com","Growing",(5,5,3,4,2,3),4,"gene_edit",["Food & FoodTech","SyntheticBio"],
       "Licensing/ingredient sales.","Regulatory path in India unclear.",
       st="Listed company - status not re-checked",crazy=True,disc=D5)
    v2("Ohalo","Agriculture","Plant Genetics","United States",None,None,
       "'Boosted breeding' to create large-scale genetic improvements in crops like potato.",
       "Reimagines breeding to get big yield leaps.","Combines plant genetics with breeding at scale.",
       "B2B licensing","Plant genetics","https://www.ohalo.co","Early-stage",(5,5,3,5,2,3),4,"gene_edit",["Biotech"],
       "Licensing.","Potato matters in India.",disc=D5)
    v2("Agrivi","Agriculture","Farm Management Software","Croatia",2012,None,
       "Farm-management and traceability software for farms and agribusinesses.",
       "Digital farm record and traceability.","Serves large and small farms globally.",
       "SaaS","Software","https://www.agrivi.com","Growing",(5,3,3,3,3,4),2,"agri_marketplace",["Software"],
       "Subscription.","Useful for FPO record-keeping.",disc=D5)
    v2("AgriBazaar","Agriculture","B2B Agri Marketplace","India",2015,None,
       "Digital agri-commodity trading and finance platform.",
       "Digital mandi and trade finance.","Online trading and financing for agri-commodities.",
       "B2B marketplace","Platform","https://www.agribazaar.com","Growing",(5,3,4,4,3,5),2,"agri_marketplace",["Supply Chain","India-first"],
       "Fees and margin.","Native.",disc=D5)
    v2("TaniHub","Agriculture","Farm-to-Consumer","Indonesia",2016,None,
       "Connects Indonesian farmers to buyers through an online marketplace.",
       "Digital farm-to-buyer link.","Combines marketplace with farmer finance.",
       "Marketplace","Platform","https://tanihub.com","Growing",(5,3,3,4,3,5),2,"agri_marketplace",["Supply Chain"],
       "Margin on trading.","Comparable to Ninjacart/DeHaat in India.",
       st="Status not re-checked - sector had restructuring in SE Asia",disc=D5)
    v2("Silent Herdsman","Agriculture","Livestock Technology","United Kingdom",None,None,
       "Wearable collars that monitor cows for heat and health.",
       "Early heat detection and health tracking for cows.","Early pioneer in dairy wearables.",
       "Hardware + SaaS","IoT, AI","https://silentherdsman.com","Growing",(5,3,4,4,4,4),3,"iot_dairy",["IoT","Dairy","Livestock"],
       "Hardware + subscription.","Heat detection helps Indian dairy fertility.",
       st="Reported raise earlier; status not re-checked",src="https://techcrunch.com/?p=977096",disc=D5)
    v2("Beta Hatch","Biotech","Insect Protein","United States",None,None,
       "Raises mealworms on agricultural by-products to produce feed protein and fertiliser.",
       "Mealworms eat farm waste and become feed.","Mealworms instead of black soldier fly.",
       "B2B","Insect rearing","https://www.betahatch.com","Early-stage",(5,4,3,4,2,4),3,"insect_protein",["Waste to Wealth","Agriculture"],
       "Sells protein, oil, frass.","Feed ingredient for poultry/aqua.",disc=D5)
    return L
