# -*- coding: utf-8 -*-
"""Batch 7 (3 Dec 2026). V1 = article fetched and read this session; V2 = listed in a dated article, headline facts only."""
D7 = "2026-12-03"

def entries(E):
    L = []; a = L.append
    def mk(ver):
        def f(*args, **kw):
            kw["ver"] = ver; kw.setdefault("disc", D7)
            if ver == "V1": kw.setdefault("stat", "Operating")
            a(E(*args, **kw))
        return f
    v1, v2 = mk("V1"), mk("V2")
    v1("Green Aero","SpaceTech","Propulsion & Drones","India",None,"Prithwish Kundu",
       "Builds small jet engines and transonic/supersonic drone and collaborative combat aircraft platforms.",
       "Indigenous jet engines with 100+ hot-fire tests in the sub-kN class.","Owns the engine, the flight software and the avionics instead of buying them.",
       "Hardware / defence supply","Jet propulsion, autonomous flight control, GNSS-denied navigation","","Early-stage",(1,5,3,4,3,5),3,"hardware",["DeepTech","India-first","Drones"],
       "Sells engines and drone platforms, mainly defence.","Built in India; relevant to Indian drone and defence supply chains rather than to farming.",
       crazy=True,st="Operating - $14M Series A led by Crane Ventures (Dec 2026)",fund="$14M Series A (Dec 2026)",
       src="https://evertiq.com/news/2026-12-02-indian-aerospace-startup-green-aero-raises-14-million")
    v1("Ripik.ai","Robotics","Industrial Vision","India",None,None,
       "Adds AI vision and robotics to factory floors for industrial automation.",
       "Plug-in AI for plants that already run.","Software layer over existing machines.",
       "SaaS","Computer vision, AI","","Growing",(2,3,4,3,4,5),2,"autonomy_kit",["AI","India-first","Industry"],
       "Sells software to manufacturers.","Indian; food-processing plants are a natural customer.",
       st="Operating - $14M raise reported (Nov 2026)",fund="$14M (Nov 2026)",
       src="https://inforcapital.com/news/startup-funding-news-today-november-30-2026-astrobase-allink-biotherapeutics-ripikai-ziina-more/")
    v1("nunos","Climate Tech","Manure to Fertiliser","Germany",2024,"Tim Paulke, Fabian Mielbach",
       "Turns cattle manure and biogas residue into a cleaner, more stable fertiliser.",
       "Fertiliser from manure using a process designed to recycle waste in space habitats.","German Aerospace Center (DLR) spin-off; the output smells less and keeps its nutrients.",
       "Product sales","Nitrogen recycling originally for closed space habitats","","Early-stage",(5,5,3,4,2,5),4,"waste_materials",["Waste to Wealth","Space spin-off","Fertiliser"],
       "Sells upgraded fertiliser made from manure.","India has huge dairy manure volumes; a space-grade recycling route could upgrade it.",
       crazy=True,st="Operating - EUR 570K pre-seed led by NRW.BANK (Sep 2026)",fund="EUR 570K pre-seed (Sep 2026)",
       src="https://dealroom.co/news/152718-space-tech-spin-off-nunos-raises-570k-to-turn-manure-into-premium-fertil/")
    v1("Verley","Food & FoodTech","Precision Fermentation","France",2021,"Stephane Mac Millan, Helene Briand",
       "Makes beta-lactoglobulin whey protein by precision fermentation with Aspergillus oryzae.",
       "Dairy protein made by fungi, no cow.","Targets a single protein, BLG, with a fungal host that secretes it.",
       "B2B ingredient","Precision fermentation (Aspergillus oryzae)","","Growing",(3,4,4,4,3,4),3,"precision_ferm",["Precision Fermentation","Dairy"],
       "Sells protein ingredients to food makers.","India is the largest milk producer; whey proteins are largely imported.",
       st="Operating - EUR 32M Series A (Feb 2026)",fund="EUR 32M ($38M) round, Feb 2026",
       src="https://agfundernews.com/precision-fermentation-startup-verley-raises-38m-series-a-as-blg-unlocks-new-segment-of-protein-market")
    v1("Fermeate","Biotech","Optogenetic Fermentation","United States",2024,"Kevin Xu, Saurabh Malani",
       "Uses light-controlled genes to make fermentation cells more productive in existing tanks.",
       "Light switches that tune what microbes make.","Can be retrofitted to existing stainless-steel fermenters.",
       "Licensing / services","Optogenetics, AI","","Early-stage",(2,5,3,4,2,3),3,"synbio",["Biotech","Fermentation"],
       "Technology licences and services to fermentation operators.","Could lower costs for Indian biomanufacturing plants.",
       crazy=True,st="Operating - $2M seed led by Newfund (Apr 2026)",fund="$2M seed (Apr 2026)",
       src="https://agfundernews.com/fermeate-raises-2m-to-deliver-step-change-in-precision-fermentation-economics-with-optogenetics")
    v1("Space Forge","SpaceTech","In-space Manufacturing","United Kingdom",None,"Joshua Western, Andrew Bacon",
       "Makes semiconductor crystals in microgravity and returns them to Earth.",
       "Cleaner wafer materials grown in orbit.","Builds its own return system: heat shield and a net to catch satellites.",
       "B2B materials","Microgravity crystal growth, re-entry","https://www.spaceforge.com","Growing",(1,5,3,4,3,3),3,"hardware",["Space","Manufacturing"],
       "Sells space-grown materials.","Not agricultural; relevant to future space-economy thinking.",
       crazy=True,st="Operating - GBP 22.6M Series A led by NATO Innovation Fund (May 2025)",fund="GBP 22.6M ($30M) Series A",
       src="https://techcrunch.com/2025/05/31/space-forge-raises-30m-series-a-to-make-chip-materials-in-space")
    v2("Longshot Space","SpaceTech","Launch","United States",None,None,
       "Aims to cut orbital cargo cost with hydrogen-powered kinetic launchers.",
       "A giant gun instead of a rocket.","Kinetic launch rather than chemical staging.",
       "Launch services","Kinetic launcher","","Early-stage",(1,5,3,4,1,3),2,"hardware",["Space"],
       "Per-kg launch pricing.","Cheaper launch lowers future space-agri costs.",
       crazy=True,st="Listed in TechCrunch Disrupt 2026 Startup Battlefield Top 20",src="https://techcrunch.com/2026/10/13/the-2026-startup-battlefield-top-20-from-organs-to-orbit-and-everything-in-between/")
    return L
