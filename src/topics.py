import re

TOPIC_WORDS = {
"sport": ["mpira", "michezo", "soka", "ligi", "kombe", "umupira", "imikino",
"wasanni", "kwallon", "football", "fc", "league", "cup", "olympic"],
"politics": ["abaminisitiri", "abayobozi", "abanyamategeko", "siasa", "serikali", "rais", "uchaguzi", "waziri", "politiki",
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
"births", "deaths", "people", "actresses", "actors", "abanyarwanda", "abagore", "abagabo"],
}

# Starter keywords for so, zu, am, yo, ig (check with a speaker of each language
# and extend using the category words printed by parse.py)
EXTRA_WORDS = {
"sport": ["ciyaaraha", "kubadda", "ibhola", "umdlalo", "እግር", "ኳስ", "ስፖርት", "ውድድር",
"bọọlu", "ìdíje", "egwuregwu", "bọọlụ"],
"politics": ["siyaasada", "xukuumadda", "madaxweyne", "doorashada", "ukhetho", "umbusazwe",
"ፖለቲካ", "መንግሥት", "ምርጫ", "ọ̀rọ̀", "ìjọba", "ìdìbò", "ndọrọndọrọ", "gọọmentị", "onyeisi"],
"health": ["caafimaad", "cudur", "xanuun", "impilo", "isifo", "ጤና", "በሽታ", "ìlera", "àìsàn", "ahụike", "ọrịa"],
"education": ["waxbarasho", "dugsi", "waxbarashada", "imfundo", "isikole", "ትምህርት", "ት/ቤት", "ẹ̀kọ́", "ilé-ìwé", "agụmakwụkwọ", "ụlọakwụkwọ"],
"entertainment": ["fanka", "muusiko", "riwaayad", "umculo", "ifilimu", "ሙዚቃ", "ፊልም", "orin", "fíìmù", "egwu", "ihe-nkiri"],
"religion": ["diinta", "islaamka", "kiniisadda", "inkolo", "isonto", "ሃይማኖት", "ቤተክርስቲያን", "ẹ̀sìn", "ṣọ́ọ̀ṣì", "okpukpe", "chọọchị"],
"science": ["sayniska", "cilmiga", "isayensi", "ሳይንስ", "ሳይንሳዊ", "ìmọ̀-ẹ̀rọ", "sayensị", "mgbakọ"],
"people": ["dadka", "dhalasho", "dhimasho", "abantu", "ukuzalwa", "ሰዎች", "ልደት", "ሞት", "ènìyàn", "ọjọ́-ìbí", "ndị", "amụrụ"],
}
for _topic, _words in EXTRA_WORDS.items():
    TOPIC_WORDS[_topic].extend(_words)

def label_topic(title, categories):

    text = title + " " + " ".join(categories)
    words = re.findall(r"\w+", text.lower().replace("_", " "))
    best_topic = "other"
    best_count = 0
    for topic in TOPIC_WORDS:
        count = 0
        for w in words:
            # exact match, or the word starts with a keyword (handles prefixes/plurals)
            if any(w == k or (len(k) >= 5 and w.startswith(k)) for k in TOPIC_WORDS[topic]):
                count = count + 1
        if count > best_count:
            best_topic = topic
            best_count = count
    return best_topic