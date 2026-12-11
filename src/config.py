
USER_AGENT = "AIMS-BDA-2026-A2-group3/1.0 (contact: your.name@aims.ac.rw)"

EDITIONS = ["sw", "rw", "ha", "yo", "am", "so", "zu", "ig"]

DOMAINS = []
for e in EDITIONS:
    DOMAINS.append(e)
    DOMAINS.append(e + ".m")

MAIN_PAGES = {
"sw": "Mwanzo",
"rw": "Intangiriro",
"ha": "Babban_shafi",
"yo": "Ojúewé_Àkọ́kọ́",
"am": "ዋናው_ገጽ",
"so": "Bogga_Hore",
"zu": "Ikhasi_Elikhulu",
"ig": "Ihu_mbụ",
}

import os
RAW_SHARED = os.environ.get("RAW_SHARED", "data/bronze/pageviews_shared")  # override to test on a small folder 
RAW_OWN = "data/bronze/pageviews_own" 
SILVER = "data/silver"
GOLD = "data/gold"

MIN_VIEWS = 50 #
MAX_HOUR_SHARE = 0.5 