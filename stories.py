"""Story data for the news-image-20261203 broadsheet.

Every story below happened, or was first reported, on Thursday
3 December 2026 (UTC day). Each carries at least two independent
sources, printed on the page directly beneath the story, and a status:
CONFIRMED (two or more outlets), OFFICIAL (on the record) or REPORTED
(one hard outlet plus corroboration, or a claim framed as a claim).
"""

# The thirteen illustrated panels, in reading order.
PANELS = [
    {
        "place": "KYIV, UKRAINE",
        "headline": "Missile hits Kyiv shopping centre: 4 dead, 26 hurt",
        "body": "A Russian ballistic missile struck the Obolon shopping centre "
                "on the third day of strikes on the capital. Germany "
                "summoned Moscow's ambassador.",
        "sources": "AP · BBC · Reuters",
        "status": "CONFIRMED",
        "scene": "blast",
    },
    {
        "place": "RIYADH, SAUDI ARABIA",
        "headline": "Missile debris wounds four in Riyadh",
        "body": "A Houthi missile was intercepted over the Saudi capital; "
                "at a naval base, Syria's navy chief and three officers "
                "were killed the same day.",
        "sources": "AFP · AP · Reuters",
        "status": "CONFIRMED",
        "scene": "missile",
    },
    {
        "place": "STRAIT OF HORMUZ",
        "headline": "Tehran says tanker hit a mine in Hormuz",
        "body": "Iran's Guards said a tanker struck a sea mine leaving "
                "the strait; no vessel was named.",
        "sources": "Reuters · IRIB",
        "status": "REPORTED",
        "scene": "tanker",
    },
    {
        "place": "WASHINGTON, UNITED STATES",
        "headline": "Nvidia chief grilled over chips reaching China",
        "body": "Jensen Huang told senators Nvidia chips are being "
                "smuggled to China; his lawyer disagreed.",
        "sources": "Reuters · AP",
        "status": "CONFIRMED",
        "scene": "chip",
    },
    {
        "place": "CLIMATE",
        "headline": "Strongest El Niño since records began",
        "body": "The WMO confirmed the strongest El Niño since the "
                "1950s; November was the first 2.05°C month.",
        "sources": "WMO · BBC",
        "status": "OFFICIAL",
        "scene": "storm",
    },
    {
        "place": "KATHMANDU, NEPAL",
        "headline": "3,915 missing flood victims declared dead",
        "body": "Nepal declared 3,915 people missing since August's floods "
                "legally dead, taking the disaster's toll to 5,366.",
        "sources": "ITV · BBC",
        "status": "CONFIRMED",
        "scene": "flood",
    },
    {
        "place": "NEW DELHI, INDIA",
        "headline": "Parliament votes to expand itself",
        "body": "India's parliament passed a bill growing the Lok Sabha "
                "from 550 to 850 seats, 177–65 in the upper house; state "
                "legislatures vote next.",
        "sources": "AP · Reuters",
        "status": "CONFIRMED",
        "scene": "vote",
    },
    {
        "place": "TIANJIN, CHINA",
        "headline": "Kim ends first state visit to China",
        "body": "A tour of Tianjin closed Kim Jong Un's first state visit "
                "to China, after talks with Xi Jinping on trade and "
                "security.",
        "sources": "Xinhua · CNN",
        "status": "CONFIRMED",
        "scene": "summit",
    },
    {
        "place": "JERUSALEM, ISRAEL",
        "headline": "Eisenkot back on track",
        "body": "Bennett's partners break with him over coalition talks.",
        "sources": "Reuters · Journal of Occurrences",
        "status": "CONFIRMED",
        "scene": "courthouse",
    },
    {
        "place": "PORT-AU-PRINCE, HAITI",
        "headline": "Forces retake Carrefour",
        "body": "Police seize power plant and coast guard HQ from gangs.",
        "sources": "UPI · Miami Herald",
        "status": "CONFIRMED",
        "scene": "patrol",
    },
    {
        "place": "ADDIS ABABA, ETHIOPIA",
        "headline": "Ethiopia gets a presidency",
        "body": "Abiy becomes president in April 2027 under the new system.",
        "sources": "Reuters · Addis Standard",
        "status": "CONFIRMED",
        "scene": "ballot",
    },
    {
        "place": "GAZA",
        "headline": "Storms flood Gaza tents",
        "body": "20,000 tents under water; hospital fuel days from gone.",
        "sources": "Reuters · Open Chronicle",
        "status": "REPORTED",
        "scene": "tents",
    },
    {
        "place": "FOOTBALL",
        "headline": "Barnes sinks United",
        "body": "Arsenal held at Brentford; Chelsea win at the death.",
        "sources": "Sky Sports · Stadium Astro",
        "status": "CONFIRMED",
        "scene": "football",
    },
]

# Stories 14-33: numbered one-liners. "line" is place + headline and is
# kept short enough to sit on one line of the page.
ONE_LINERS = [
    ("PARIS", "France votes 134–0 on Haiti indemnity",
     "Haitian Times · NAGO News", "CONFIRMED"),
    ("SEOUL", "Kim Keon Hee sentence upheld",
     "AP · Reuters", "CONFIRMED"),
    ("OSLO", "Nobel peace chair removed by Labour",
     "BBC · Journal of Occurrences", "CONFIRMED"),
    ("COPENHAGEN", "Denmark joins French deterrent",
     "Reuters · Élysée", "CONFIRMED"),
    ("OTTAWA", "Carney concedes 2030 climate target",
     "AP · Canadian Press", "CONFIRMED"),
    ("LONDON", "UK bans public-body ransom payments",
     "BBC · Open Chronicle", "CONFIRMED"),
    ("WASHINGTON", "White House mum on Epstein bill",
     "CNN · Reuters", "CONFIRMED"),
    ("WASHINGTON", "Trump weighs replacing Hegseth",
     "Washington Post · Open Chronicle", "REPORTED"),
    ("WASHINGTON", "Court split on assault-weapon bans",
     "AP · Reuters", "CONFIRMED"),
    ("MOSCOW", "Envoys summoned over ‘fake’ call",
     "Reuters · Open Chronicle", "CONFIRMED"),
    ("BERLIN", "Russian envoy summoned over Kyiv",
     "BBC · Open Chronicle", "CONFIRMED"),
    ("BEIRUT", "Roads blocked over Hezbollah case",
     "Reuters · Journal of Occurrences", "CONFIRMED"),
    ("NYALA", "Drone strike hits UN guesthouse",
     "United Nations · Journal of Occurrences", "REPORTED"),
    ("MEXICO CITY", "Four mayors held in graft sweep",
     "Bloomberg · Sonora Presente", "CONFIRMED"),
    ("CARACAS", "González to return from exile",
     "Straits Times · Open Chronicle", "CONFIRMED"),
    ("VATICAN CITY", "Abuse review faults Church",
     "Reuters · Open Chronicle", "REPORTED"),
    ("MARKETS", "Bitcoin falls to two-year low",
     "Reuters · Journal of Occurrences", "CONFIRMED"),
    ("TECHNOLOGY", "Big Tech told: go post-quantum",
     "BBC · Reuters", "CONFIRMED"),
    ("PORT SHUAIBA", "‘Every effort’ in drone deaths",
     "AP · Just Security", "CONFIRMED"),
    ("PAPUA", "At least 38 dead in unrest",
     "Amnesty International · Reuters", "REPORTED"),
]

# The day in numbers: (big figure, label) pairs for the numbers strip.
NUMBERS = [
    ("2.05°C", "November heat above\npre-industrial levels"),
    ("5,366", "Nepal flood toll after\nthe missing are declared"),
    ("850", "Seats India's Lok Sabha\nvotes to grow to"),
    ("134–0", "France's vote on the\nHaiti indemnity panel"),
    ("20,000+", "Gaza tents flooded by\nthe winter storms"),
    ("9,172", "People displaced by\nthe unrest in Papua"),
]

# The day in UTC: (hour, place, tag) entries for the timeline strip.
TIMELINE = [
    ("02:00", "SEOUL", "sentence upheld"),
    ("06:00", "KATHMANDU", "missing declared dead"),
    ("08:00", "KYIV", "missile hits mall"),
    ("11:00", "RIYADH", "debris wounds four"),
    ("13:00", "HORMUZ", "tanker mine claim"),
    ("15:00", "WASHINGTON", "Huang grilled"),
    ("17:00", "TIANJIN", "Kim visit closes"),
    ("19:30", "LONDON", "six league matches"),
]

# Date check: big stories deliberately left out, with the day they
# actually belong to. Proves the page is 3 December and nothing else.
DATE_CHECK = [
    ("Warren Buffett dies at 96", "reported 1 December"),
    ("Kim Jong Un arrives in Beijing", "reported 1 December"),
    ("Senate passes Epstein files bill", "reported 2 December"),
    ("Barcelona beat Atlético in La Liga", "reported 2 December"),
    ("FAO–WFP hunger hotspots report", "reported 27 November"),
]

# Map pins for the thirteen panels: (story number, lon, lat).
PINS = [
    (1, 31.0, 50.4),      # Kyiv
    (2, 46.7, 24.6),      # Riyadh
    (3, 56.3, 26.6),      # Strait of Hormuz
    (4, -77.0, 38.9),     # Washington
    (5, 178.0, -17.7),    # Fiji, for the El Niño panel
    (6, 84.1, 28.4),      # Kathmandu
    (7, 77.2, 28.6),      # New Delhi
    (8, 117.2, 39.1),     # Tianjin
    (9, 35.2, 31.8),      # Jerusalem
    (10, -72.3, 18.5),    # Port-au-Prince
    (11, 38.8, 9.0),      # Addis Ababa
    (12, 34.3, 31.4),     # Gaza
    (13, -0.1, 51.5),     # London, for the football panel
]

REGION_COUNTS = ("EUROPE 9 · MIDDLE EAST 5 · ASIA 5 · AMERICAS 8 · "
                 "AFRICA 2 · OCEANIA 2 · GLOBAL 2")
