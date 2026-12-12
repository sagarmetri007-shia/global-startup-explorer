# -*- coding: utf-8 -*-
"""Batch 15 (12 Dec 2026, evening). V2 = headline facts from one article read each."""
D = "2026-12-12"
INC = "https://inc42.com/buzz/from-greenjoules-to-misteo-indian-startups-raised-over-25-mn-this-week/"
YS = "https://yourstory.com/2026/12/weekly-funding-roundup-nov-28-dec-4-vc-inflows-indian-startups-modest-rise"
INTL = "https://dealroom.co/news/151083-interlune-raises-5m-to-build-moon-infrastructure-not-just-mine-it/"
RDV = "https://dealroom.co/news/167651-rendezvous-robotics-raises-20m-to-build-spacecraft-that-assemble-themsel/"
NOV = "https://dealroom.co/news/179700-novolyze-lands-fresh-funding-to-bring-ai-to-food-safety-floors/"

def entries(E):
    L = []; a = L.append
    def v2(*args, **kw):
        kw["ver"] = "V2"; kw.setdefault("disc", D); a(E(*args, **kw))
    v2("Greenjoules","Climate Tech","Industrial Energy Efficiency","India",None,None,
       "Indian climate-tech company; raised a $16M Series B as part of a larger round (Nov 2026).",
       "Not stated in the source.","Not stated in the source.","B2B","Climate tech (details not stated)","","Growing",(2,3,3,4,3,5),3,"hardware",["Climate","Energy"],
       "Not stated.","Indian climate tech; indirect link to agri-processing energy use.",
       fund="$16M Series B (Nov 2026), led by Smbhav Venture Fund and Climate Pledge Fund; Strategic Autonomy Fund and Rainmatter also invested",src=INC)
    v2("ECOPATH","Climate Tech","Recycling","India",None,None,
       "Indian climate-tech seed-stage startup; raised $238K from Social Alpha and Gemcorp Recycling & Technologies.",
       "Not stated in the source.","Not stated in the source.","B2B","Recycling (details not stated)","","Early-stage",(2,3,3,3,1,5),3,"hardware",["Recycling","Climate"],
       "Not stated.","Circular-economy startup; the source gives no product detail.",
       fund="$238K seed (Nov 2026) from Social Alpha and Gemcorp Recycling & Technologies",src=INC)
    v2("Recykal","Climate Tech","Waste & Recycling","India",None,None,
       "Indian waste-and-recycling company; the source notes an undisclosed raise from cricketer Sachin Tendulkar.",
       "Not stated in the source.","Not stated in the source.","B2B","Recycling platform","","Growing",(2,3,3,3,3,5),3,"hardware",["Recycling","Waste"],
       "Not stated.","Waste-to-resource model; agri-waste angle unconfirmed.",
       fund="Undisclosed; investor named is Sachin Tendulkar (Nov 2026)",src=INC)
    v2("Freyr Energy","Climate Tech","Rooftop Solar","India",None,None,
       "Indian rooftop-solar company; raised $10M from Mirova, an affiliate of Natixis Investment Managers.",
       "Not stated in the source.","Not stated in the source.","B2C / B2B","Rooftop solar","","Growing",(3,2,3,4,3,5),4,"hardware",["Solar","Energy"],
       "Not stated.","Solar for farms and cold chain is a natural extension; unconfirmed.",
       fund="$10M from Mirova (Dec 2026)",src=YS)
    v2("Interlune","SpaceTech","Lunar Resources","United States",2020,None,
       "Seattle company that began by extracting helium-3 and other resources from lunar soil and is expanding into space infrastructure and survival services.",
       "Helium-3 extraction process, now also adapted for use on Earth.","Not stated in the source.","B2B","Lunar resource extraction","","Early-stage",(3,5,3,4,2,3),4,"hardware",["Moon","Helium-3"],
       "Not stated.","Space-resource and in-situ-utilisation ideas feed long-run space-agriculture thinking.",
       fund="$5M convertible SAFE (Sept 2026); investors not named",src=INTL,st="CEO Rob Meyerson per the source; founders not named.")
    v2("Rendezvous Robotics","SpaceTech","In-orbit Assembly","United States",None,None,
       "Golden, Colorado company building modular spacecraft from hexagonal tiles about 1 m wide that self-assemble in orbit using electromagnetic fields.",
       "Self-assembling TESSERAE tiles, a technology credited to MIT's Dr Ariel Ekblaw.","Not stated in the source.","B2B / government","Self-assembling spacecraft","","Early-stage",(3,5,3,4,2,3),4,"hardware",["Orbital assembly","Modular"],
       "Not stated.","Self-assembling structures are relevant to future orbital habitats and farms.",
       fund="$20M oversubscribed seed (Oct 2026) led by MaC Venture Capital and Toyota Ventures; others include University of Michigan Endowment and Astera",src=RDV,st="CEO Joe Landon per the source; founders not named.")
    v2("Novolyze","Food & FoodTech","Food Safety","United States",None,"Karim-Franck Khinouche",
       "Cambridge, Massachusetts platform that helps food and beverage makers run preventive food-safety and quality operations and turns plant-floor activity into data.",
       "Preventive food-safety platform used by Coca-Cola, PepsiCo and Darigold.","Not stated in the source.","B2B SaaS","Food-safety software","","Scaling",(4,3,4,4,4,3),3,"hardware",["Food safety","Quality"],
       "Not stated.","Food-safety traceability suits Indian processors and exporters.",
       fund="New round (amount undisclosed, Dec 2026) with COMIR; earlier $15M Series A led by WAVE Equity Partners",src=NOV,st="Founder and CEO Karim-Franck Khinouche per the source.")
    return L
