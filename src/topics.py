import re
from turtle import title

from matplotlib import text
TOPIC_WORDS = {
"sport": ["mpira", "michezo", "soka", "ligi", "kombe", "umupira", "imikino",
"wasanni", "kwallon", "football", "fc", "league", "cup", "olympic"],
"politics": ["siasa", "serikali", "rais", "uchaguzi", "waziri", "politiki",
"siyasa", "gwamnati", "president", "election", "minister", "party"],
"health": ["afya", "ugonjwa", "magonjwa", "dawa", "ubuzima", "indwara",
"lafiya", "cuta", "health", "disease", "medicine"],
"education": ["elimu", "shule", "chuo", "uburezi", "amashuri", "ilimi",
"makaranta", "university", "school", "education"],
"entertainment": ["filamu", "muziki", "wanamuziki", "film", "music",
"musician", "singer", "album", "television", "nollywood"],
"religion": ["dini", "kanisa", "biblia", "idini", "addini", "musulunci",
"religion", "church", "islam", "bible"],
"science": ["sayansi", "hisabati", "teknolojia", "siyansi", "kimiyya",
"science", "physics", "chemistry", "biology", "mathematics"],
"people": ["waliozaliwa", "waliofariki", "watu", "abantu", "mutane",
"births", "deaths", "people"],
}
def label_topic(title, categories):

    text = title + " " + " ".join(categories)
    words = re.findall(r"\w+", text.lower().replace("_", " "))
    best_topic = "other"
    best_count = 0
    for topic in TOPIC_WORDS:
        count = 0
        for w in words:
            if w in TOPIC_WORDS[topic]:
                count = count + 1
        if count > best_count:
            best_topic = topic
            best_count = count
    return best_topic