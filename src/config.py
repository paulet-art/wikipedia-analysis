USER_AGENT = "AIMS-BDA-2026-A2-group3/1.0 (contact: your.name@aims.ac.rw)"

EDITIONS = ["sw", "rw", "ha", "yo", "am", "so", "zu", "ig"]
EDITION_NAMES = {"sw": "Swahili", "rw": "Kinyarwanda", "ha": "Hausa", "yo": "Yoruba", "am": "Amharic", "so": "Somali", "zu": "Zulu", "ig": "Igbo"}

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
RAW_SHARED = os.environ.get("RAW_SHARED", "data/bronze/pageviews_shared")
RAW_OWN = RAW_SHARED

DAYS = ["20261125", "20261126", "20261127", "20261128", "20261129"]
HOURS = ["00", "06", "12", "18"]

SILVER = "data/silver"
GOLD = "data/gold"

MIN_VIEWS = 5
MAX_HOUR_SHARE = 0.6
TIMEZONE = "Africa/Kigali"
UTC_OFFSET_HOURS = 2
