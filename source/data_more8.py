# -*- coding: utf-8 -*-
"""Batch 10 (4 Dec 2026, evening). V1 = article fetched and read; V2 = headline or dated-older facts."""
D10 = "2026-12-04"

def entries(E):
    L = []; a = L.append
    def mk(ver):
        def f(*args, **kw):
            kw["ver"] = ver; kw.setdefault("disc", D10)
            if ver == "V1": kw.setdefault("stat", "Operating")
            a(E(*args, **kw))
        return f
    v1, v2 = mk("V1"), mk("V2")
    v1("Sunshiki","Climate Tech","Methane-cutting Feed","Japan",None,None,
       "Grows the Japanese seaweed Kagikenori on land and adds a little to cattle feed to reduce methane from burps.",
       "A seaweed feed additive that cuts cattle methane, made in land-based tanks.","University of Kochi origin; AI tunes light and water temperature in the tanks.",
       "B2B feed additive","Land-based seaweed aquaculture, AI environment control","","Early-stage",(5,5,4,5,2,4),4,"biologicals",["Methane","Seaweed","Dairy"],
       "Sells feed additive to dairy and beef producers.","India has the world's largest cattle herd; methane-cutting feed is a big open market.",
       crazy=True,st="Operating - JPY 80M pre-seed led by SBI Shinsei and Sumitomo Mitsui Trust (Sep 2026)",fund="JPY 80M pre-seed (Sep 2026)",
       src="https://thebridge.jp/en/2026/09/sunshiki-raises-%c2%a580-million-in-pre-seed-funding-to-reduce-cattle-methane-emissions-with-seaweed")
    v1("TakeMe2Space","SpaceTech","Orbital Data Centres","India",2024,"Ronak Kumar Samantray",
       "Hyderabad startup building AI data-centre capacity in orbit; its OrbitLab lets users upload AI models to satellites and pay for compute time.",
       "Rent a satellite's computer: upload your AI model, pay only for run time.","Ran external code on an ISRO PSLV experiment module satellite and sent encrypted results back.",
       "Satellite-as-a-service","In-orbit AI inference, optical links","","Early-stage",(2,5,4,4,3,5),3,"remote_sensing",["Space","AI","India-first"],
       "Pay-per-use compute time on satellites.","Indian from day one; on-orbit AI can speed crop-imagery analysis.",
       crazy=True,st="Operating - USD 5M led by Chiratae Ventures (Jan 2026)",fund="USD 5M (Jan 2026)",
       src="https://india.entrepreneur.com/?p=92304")
    v1("InspeCity","SpaceTech","In-orbit Servicing","India",2022,"Arindrajit Chowdhury",
       "Builds spacecraft to refuel, inspect and extend the life of satellites, and to deorbit them.",
       "Petrol pump and repair shop for satellites in orbit.","Own propulsion (GITA), sensing (CHAKSU), robotic arms (RAMA) and docking (SPARSH).",
       "Servicing contracts","Robotic manipulation, docking, propellant transfer","","Early-stage",(1,5,3,4,3,5),3,"hardware",["Space","India-first","DeepTech"],
       "Sells life-extension and servicing to satellite operators.","Built in India with iDEX support.",
       crazy=True,st="Operating - INR 100 crore pre-Series A led by Speciale Invest (Aug 2026)",fund="INR 100 crore (~USD 10.5M), Aug 2026",
       src="https://india.entrepreneur.com/business-news/inspecity-raises-inr-100-cr-in-pre-series-a-funding")
    v1("Kepler Aerospace","SpaceTech","Mission Operations","India",None,"Navneet Singh",
       "Bengaluru space-infrastructure company running mission operations and 70+ ground stations, now deploying six swarming ISR satellites.",
       "Mission operations as a service for most Indian space companies.","Swarming satellites that coordinate without waiting for ground stations.",
       "Services + defence","Ground-station network, avionics, satellite swarming","","Early-stage",(1,4,4,4,4,5),3,"remote_sensing",["Space","India-first","Defence"],
       "Sells operations and avionics as services.","Indian; iDEX prime contracts.",
       st="Operating - USD 8M seed led by Blue Ashva Capital; ~USD 4M iDEX grants (2026)",fund="USD 8M seed",
       src="https://yourstory.com/2026/09/kepler-aerospace-bags-8-million-deploy-autonomous-swarming-satellites")
    v1("VyomIC","SpaceTech","Atomic Clocks","India",None,None,
       "Builds indigenous miniature atomic clocks for a planned low-earth-orbit navigation network.",
       "Home-grown atomic clock for space navigation.","Combines miniature atomic clocks with oven-controlled crystal oscillators and steering algorithms.",
       "Hardware / components","Atomic clocks, LEO-PNT","","Early-stage",(1,5,3,4,2,5),2,"hardware",["Space","India-first","DeepTech"],
       "Sells timing hardware.","Indian navigation independence; supports precision-farming timing.",
       crazy=True,st="Operating - up to USD 1.7M IN-SPACe grant (Nov 2026) after USD 1.6M pre-seed",fund="USD 1.6M pre-seed + up to USD 1.7M grant",
       src="https://dealroom.co/news/168624-indias-in-space-grants-vyomic-1-32m-to-build-homegrown-atomic-clocks/")
    v1("Astrome Technologies","SpaceTech","Signals Intelligence","India",None,None,
       "Bengaluru company building a constellation of 50 kg microsatellites that detect radio signals, with AI processing on the ground.",
       "Sovereign AI-enabled signals-intelligence satellites.","Government debt from the RDI Fund covers about half of a Rs 128 crore project.",
       "Defence data","ELINT payloads, AI ground software","","Early-stage",(1,4,3,4,3,5),2,"remote_sensing",["Space","India-first","Defence"],
       "Sells intelligence data.","Indian; defence-focused rather than agricultural.",
       st="Operating - Rs 64 crore (~USD 6.84M) convertible debt from Technology Development Board (Nov 2026)",fund="Rs 64 crore RDI Fund debt (Nov 2026)",
       src="https://dealroom.co/news/172206-india-backs-astromes-ai-spy-satellite-plan-with-6-84m/")
    v2("Vertical Future","Agriculture","Space Farming","United Kingdom",None,None,
       "London company that makes fully robotic vertical farms and won a UK Space Agency award to build an autonomous farm for Axiom's commercial space station.",
       "Autonomous farm designed for orbit.","Uses a water-and-fertiliser 'pillow' for plants in microgravity; sells the growing towers.",
       "Equipment sales","Robotic vertical farming","","Growing",(5,5,3,4,3,3),3,"vertical_farm",["Space Farming","Vertical Farming"],
       "Sells vertical-farm towers.","Controlled-environment farming for dense Indian cities.",
       crazy=True,st="Facts from April 2024 article (GBP 1.5M UK Space Agency award; orbit deployment planned 2026) - current status not confirmed",
       src="https://thenextweb.com/news/vertical-future-farming-startup-grow-crops-axiom-space-station")
    return L
