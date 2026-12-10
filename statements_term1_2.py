# =========================================================
# statements_term1_2.py
# Year 7 English  |  Term 1.2  |  Comment bank (version 10)
# Text banks only. No app logic lives in this file.
#
# HOW IT WORKS
#   Reading: ONE band for fiction and non-fiction, plus a genre choice
#     (both / better in fiction / better in non-fiction).
#     Skills: retrieval, inference, vocabulary in context.
#   Writing: ONE band for quest build-ups and reports, plus a genre choice
#     (both / better in build-up / better in report).
#     Skills: features; grammar (narrative tenses in build-ups, passive and
#     zero conditional in reports); structure (order, connectives,
#     reasoning); vocabulary.
#   The teacher ticks which skills are strengths and which is the next step,
#   each with its own grade. Nothing is chosen at random: the sentence names
#   only the ticked skills, the genre wording follows the choice, and when
#   one genre is stronger the next step targets the other genre.
#   Overall effort closes the comment.
#
# LADDERS (same rule as the inference ladder agreed with the teacher)
#   100 extension | 90 consistently T1 | 85 often T1 | 80 consistently T2 |
#   75 sometimes T2 | 70 independently T3 | 65 needed reminders to T3 |
#   60 independently T4 | 55 own descriptor (T5) | 40 own descriptor (T6)
#   Each entry is (achieved, next step); the next step is the band above.
#   Achieved follows "In reading, she"; next step follows "she should".
#   {poss} = his / her / their.
# =========================================================

TERM_ID = "term1_2"
TERM_LABEL = "Term 1.2"
TARGET_CHARS = 499
MAX_STRENGTHS_PER_AREA = 2
MAX_NEXT_PER_AREA = 1

BANDS = [100, 90, 85, 80, 75, 70, 65, 60, 55, 40]
BAND_LABELS = {100: "Beyond expectations"}

LEVELS = ["exceeding", "excelling", "strong", "secure", "developing", "emerging"]


def six(*items):
    assert len(items) == 6, items
    return dict(zip(LEVELS, items))


def habit_level(band):
    for cut, lvl in ((95, "exceeding"), (85, "excelling"), (75, "strong"), (65, "secure"), (55, "developing")):
        if band >= cut:
            return lvl
    return "emerging"


opening_phrases = ["This term,", "In Term 1.2,"]
area_leads = {
    "reading": ["In reading, {p}", "When reading, {p}"],
    "writing": ["In writing, {p}", "When writing, {p}"],
}
target_leads = ["Next term, {p} should", "To progress, {p} should", "To improve further, {p} should"]
bridge_leads = ["To improve, {p} should", "Next, {p} should"]
STRUCTURE_FRAMES = {
    "A": {"label": "Separate next steps", "targets": "separate"},
    "B": {"label": "Joined next steps", "targets": "joined"},
    "C": {"label": "Bridged next steps", "targets": "bridge"},
}

attitude_bank = {
    100: ["worked beyond the expected level with real independence", "showed exceptional drive and curiosity"],
    90: ["brought outstanding enthusiasm to every lesson", "showed exceptional focus and pride in work"],
    85: ["showed excellent commitment in every lesson", "worked with real dedication"],
    80: ["showed a confident, positive attitude", "approached learning with assurance"],
    75: ["worked reliably and engaged well", "showed consistent effort in lessons"],
    70: ["showed a good attitude and responded well to guidance", "engaged sensibly with tasks"],
    65: ["grew in confidence with encouragement", "responded positively to support"],
    60: ["engaged well when tasks were clearly structured", "worked best with a clear structure"],
    55: ["showed effort on familiar, structured tasks", "grew in focus on structured tasks"],
    40: ["made progress with regular teacher support", "responded well to close guidance"],
}

SKILL_LABELS = {
    "reading": {
        "retrieval": "Retrieval",
        "inference": "Inference",
        "vocab_context": "Vocabulary in context"
    },
    "writing": {
        "features": "Features",
        "grammar": "Grammar",
        "structure": "Structure",
        "vocabulary": "Vocabulary"
    }
}

SKILL_HINTS = {
    "writing": {
        "grammar": "narrative tenses in build-ups; passive and zero conditional in reports",
        "structure": "order, connectives, reasoning"
    }
}

GENRE_OPTIONS = {
    "reading": {
        "both": "Both",
        "fiction": "Better in fiction",
        "nonfiction": "Better in non-fiction"
    },
    "writing": {
        "both": "Both",
        "buildup": "Better in build-up",
        "report": "Better in report"
    }
}

GENRE_CLAUSE = {
    "reading": {
        "both": "in both genres",
        "fiction": "especially in fiction",
        "nonfiction": "especially in non-fiction"
    },
    "writing": {
        "both": "in both genres",
        "buildup": "especially in build-ups",
        "report": "especially in reports"
    }
}

WEAKER_CLAUSE = {
    "reading": {
        "fiction": "in non-fiction",
        "nonfiction": "in fiction"
    },
    "writing": {
        "buildup": "in reports",
        "report": "in build-ups"
    }
}

WEAKER_GENRE = {
    "buildup": "report",
    "report": "buildup"
}

EFFORT = {
    "excellent": {
        "label": "Excellent effort",
        "lines": [
            "Excellent effort; well done, {Name}.",
            "{Name} should be proud of this term's effort."
        ]
    },
    "good": {
        "label": "Good effort",
        "lines": [
            "Good, steady effort; keep it up, {Name}.",
            "{Name}'s hard work this term shows."
        ]
    },
    "inconsistent": {
        "label": "Inconsistent effort",
        "lines": [
            "Steadier effort will help {Name} achieve more.",
            "More consistent effort will unlock {poss} potential."
        ]
    },
    "not_yet": {
        "label": "Effort not yet shown",
        "lines": [
            "Greater effort next term will bring real progress.",
            "{Name} can achieve much more with greater effort."
        ]
    }
}

# Reading ladders: READING[skill][band] = (achieved, next step)
READING = {
    "general": {
        100: ("evaluated texts with insight",
              "compare how writers achieve their purposes"),
        90: ("consistently analysed texts using precise evidence",
              "evaluate texts with insight"),
        85: ("often analysed texts using precise evidence",
              "consistently analyse texts using precise evidence"),
        80: ("consistently explained ideas in texts using evidence",
              "begin to analyse texts using precise evidence"),
        75: ("sometimes explained ideas in texts using evidence",
              "consistently explain ideas in texts using evidence"),
        70: ("independently inferred ideas from texts",
              "begin to explain ideas in texts using evidence"),
        65: ("needed reminders to infer ideas from texts",
              "independently infer ideas from texts"),
        60: ("independently understood the main ideas of texts",
              "begin to infer ideas from texts"),
        55: ("understood main ideas when guided",
              "independently understand the main ideas of texts"),
        40: ("followed texts read aloud with teacher support",
              "understand the main ideas of short texts"),
    },
    "retrieval": {
        100: ("selected the most relevant information from whole texts",
              "apply retrieval skills to longer, unseen texts"),
        90: ("consistently retrieved key information precisely, with short quotations",
              "select the most relevant information from whole texts"),
        85: ("often retrieved key information precisely, with short quotations",
              "consistently retrieve key information precisely, with short quotations"),
        80: ("consistently retrieved key information accurately",
              "begin to retrieve key information precisely, with short quotations"),
        75: ("sometimes retrieved key information accurately",
              "consistently retrieve key information accurately"),
        70: ("independently located key information in the right paragraph",
              "begin to retrieve key information accurately"),
        65: ("needed reminders to locate key information in the right paragraph",
              "independently locate key information in the right paragraph"),
        60: ("independently found simple, obvious information",
              "begin to locate key information in the right paragraph"),
        55: ("found information when shown where to look",
              "independently find simple, obvious information"),
        40: ("found information with teacher support",
              "find simple, obvious information"),
    },
    "inference": {
        100: ("weighed up different interpretations of characters' feelings and motives",
              "compare how writers reveal characters"),
        90: ("consistently analysed characters' feelings and motives with precise evidence",
              "weigh up different interpretations of characters' feelings and motives"),
        85: ("often analysed characters' feelings and motives with precise evidence",
              "consistently analyse characters' feelings and motives with precise evidence"),
        80: ("consistently explained characters' feelings and motives using evidence",
              "begin to analyse characters' feelings and motives with precise evidence"),
        75: ("sometimes explained characters' feelings and motives using evidence",
              "consistently explain characters' feelings and motives using evidence"),
        70: ("independently inferred characters' feelings and motives",
              "begin to explain characters' feelings and motives using evidence"),
        65: ("needed reminders to infer characters' feelings and motives",
              "independently infer characters' feelings and motives"),
        60: ("independently identified characters' obvious feelings",
              "begin to infer characters' feelings and motives"),
        55: ("identified feelings only when stated directly",
              "independently identify characters' obvious feelings"),
        40: ("talked about characters' feelings with teacher support",
              "identify characters' obvious feelings"),
    },
    "vocab_context": {
        100: ("evaluated how the writer's word choices shape meaning",
              "compare how writers use language for effect"),
        90: ("consistently analysed the effect of the writer's word choices",
              "evaluate how the writer's word choices shape meaning"),
        85: ("often analysed the effect of the writer's word choices",
              "consistently analyse the effect of the writer's word choices"),
        80: ("consistently explained the meaning of words using context",
              "begin to analyse the effect of the writer's word choices"),
        75: ("sometimes explained the meaning of words using context",
              "consistently explain the meaning of words using context"),
        70: ("independently worked out the meaning of unfamiliar words from context",
              "begin to explain the meaning of words using context"),
        65: ("needed reminders to work out the meaning of unfamiliar words from context",
              "independently work out the meaning of unfamiliar words from context"),
        60: ("independently recognised the meaning of familiar words in context",
              "begin to work out the meaning of unfamiliar words from context"),
        55: ("worked out word meanings when given choices",
              "independently recognise the meaning of familiar words in context"),
        40: ("learned key word meanings with teacher support",
              "recognise the meaning of familiar words in context"),
    },
}

# Writing ladders: WRITING[skill][genre][band] = (achieved, next step)
# genre is "buildup", "report" or "both"; skills without genre wording use "both".
WRITING = {
    "general": {
        "both": {
            100: ("wrote with flair and control beyond the expected level",
                  "take creative risks for deliberate effects"),
            90: ("consistently wrote precise, well-crafted pieces",
                  "write with flair and control beyond the expected level"),
            85: ("often wrote precise, well-crafted pieces",
                  "consistently write precise, well-crafted pieces"),
            80: ("consistently wrote clear, well-organised pieces",
                  "begin to write precise, well-crafted pieces"),
            75: ("sometimes wrote clear, well-organised pieces",
                  "consistently write clear, well-organised pieces"),
            70: ("independently wrote organised pieces with the main features",
                  "begin to write clear, well-organised pieces"),
            65: ("needed reminders to write organised pieces with the main features",
                  "independently write organised pieces with the main features"),
            60: ("independently wrote short, simple pieces",
                  "begin to write organised pieces with the main features"),
            55: ("wrote a few linked sentences",
                  "independently write short, simple pieces"),
            40: ("wrote simple sentences with teacher support",
                  "write short, simple pieces"),
        },
    },
    "features": {
        "buildup": {
            100: ("used build-up features creatively to control tension",
                  "experiment with structure to delay the climax"),
            90: ("consistently used build-up features such as clues precisely to build tension",
                  "use build-up features creatively to control tension"),
            85: ("often used build-up features such as clues precisely to build tension",
                  "consistently use build-up features such as clues precisely to build tension"),
            80: ("consistently used build-up features such as clues effectively",
                  "begin to use build-up features such as clues precisely to build tension"),
            75: ("sometimes used build-up features such as clues effectively",
                  "consistently use build-up features such as clues effectively"),
            70: ("independently included the main build-up features",
                  "begin to use build-up features such as clues effectively"),
            65: ("needed reminders to include the main build-up features",
                  "independently include the main build-up features"),
            60: ("independently included some build-up features",
                  "begin to include the main build-up features"),
            55: ("wrote the journey as a list of events",
                  "independently include some build-up features"),
            40: ("planned a journey with teacher support",
                  "include some build-up features"),
        },
        "report": {
            100: ("shaped report features for a specific audience",
                  "judge which facts are most useful for the reader"),
            90: ("consistently used report features such as Define and Classify precisely",
                  "shape report features for a specific audience"),
            85: ("often used report features such as Define and Classify precisely",
                  "consistently use report features such as Define and Classify precisely"),
            80: ("consistently used report features such as subheadings effectively",
                  "begin to use report features such as Define and Classify precisely"),
            75: ("sometimes used report features such as subheadings effectively",
                  "consistently use report features such as subheadings effectively"),
            70: ("independently included the main report features",
                  "begin to use report features such as subheadings effectively"),
            65: ("needed reminders to include the main report features",
                  "independently include the main report features"),
            60: ("independently included some report features",
                  "begin to include the main report features"),
            55: ("wrote facts as a list",
                  "independently include some report features"),
            40: ("said facts before writing with teacher support",
                  "include some report features"),
        },
        "both": {
            100: ("adapted the features of each text type creatively",
                  "experiment with the conventions of each text type"),
            90: ("consistently used the features of build-ups and reports precisely",
                  "adapt the features of each text type creatively"),
            85: ("often used the features of build-ups and reports precisely",
                  "consistently use the features of build-ups and reports precisely"),
            80: ("consistently used the features of build-ups and reports effectively",
                  "begin to use the features of build-ups and reports precisely"),
            75: ("sometimes used the features of build-ups and reports effectively",
                  "consistently use the features of build-ups and reports effectively"),
            70: ("independently included the main features of each text type",
                  "begin to use the features of build-ups and reports effectively"),
            65: ("needed reminders to include the main features of each text type",
                  "independently include the main features of each text type"),
            60: ("independently included some features of each text type",
                  "begin to include the main features of each text type"),
            55: ("used features only when following a model",
                  "independently include some features of each text type"),
            40: ("used a frame to start each text type with teacher support",
                  "include some features of each text type"),
        },
    },
    "grammar": {
        "buildup": {
            100: ("switched between past simple and continuous for effect",
                  "use past continuous to build suspense before a sudden action"),
            90: ("consistently used past simple and continuous precisely for effect",
                  "switch between past simple and continuous for effect"),
            85: ("often used past simple and continuous precisely for effect",
                  "consistently use past simple and continuous precisely for effect"),
            80: ("consistently used past simple and continuous accurately",
                  "begin to use past simple and continuous precisely for effect"),
            75: ("sometimes used past simple and continuous accurately",
                  "consistently use past simple and continuous accurately"),
            70: ("independently used past simple and continuous in most sentences",
                  "begin to use past simple and continuous accurately"),
            65: ("needed reminders to use past simple and continuous in most sentences",
                  "independently use past simple and continuous in most sentences"),
            60: ("independently used past simple accurately in simple sentences",
                  "begin to use past simple and continuous in most sentences"),
            55: ("mixed past and present tenses within a piece",
                  "independently use past simple accurately in simple sentences"),
            40: ("wrote mainly in the present tense",
                  "use past simple accurately in simple sentences"),
        },
        "report": {
            100: ("used the passive and zero conditional to sound authoritative",
                  "vary sentence structures for clarity and authority"),
            90: ("consistently used the passive and zero conditional precisely",
                  "use the passive and zero conditional to sound authoritative"),
            85: ("often used the passive and zero conditional precisely",
                  "consistently use the passive and zero conditional precisely"),
            80: ("consistently used the passive and zero conditional accurately",
                  "begin to use the passive and zero conditional precisely"),
            75: ("sometimes used the passive and zero conditional accurately",
                  "consistently use the passive and zero conditional accurately"),
            70: ("independently formed the passive and zero conditional in most sentences",
                  "begin to use the passive and zero conditional accurately"),
            65: ("needed reminders to form the passive and zero conditional in most sentences",
                  "independently form the passive and zero conditional in most sentences"),
            60: ("independently formed simple passive sentences",
                  "begin to form the passive and zero conditional in most sentences"),
            55: ("wrote facts with mixed tenses",
                  "independently form simple passive sentences"),
            40: ("wrote facts as notes rather than sentences",
                  "form simple passive sentences"),
        },
        "both": {
            100: ("chose tenses and voice deliberately for each text type",
                  "use tense and voice to control tone and suspense"),
            90: ("consistently used narrative tenses and report grammar precisely",
                  "choose tenses and voice deliberately for each text type"),
            85: ("often used narrative tenses and report grammar precisely",
                  "consistently use narrative tenses and report grammar precisely"),
            80: ("consistently used narrative tenses and report grammar accurately",
                  "begin to use narrative tenses and report grammar precisely"),
            75: ("sometimes used narrative tenses and report grammar accurately",
                  "consistently use narrative tenses and report grammar accurately"),
            70: ("independently used narrative tenses and report grammar in most sentences",
                  "begin to use narrative tenses and report grammar accurately"),
            65: ("needed reminders to use narrative tenses and report grammar in most sentences",
                  "independently use narrative tenses and report grammar in most sentences"),
            60: ("independently used past tense in stories and present tense in reports",
                  "begin to use narrative tenses and report grammar in most sentences"),
            55: ("mixed tenses within a piece",
                  "independently use past tense in stories and present tense in reports"),
            40: ("wrote mainly in the present tense",
                  "use past tense in stories and present tense in reports"),
        },
    },
    "structure": {
        "both": {
            100: ("ordered and linked ideas into a fluent, logical whole",
                  "vary paragraph structure for deliberate effect"),
            90: ("consistently ordered and linked ideas precisely, explaining reasons",
                  "order and link ideas into a fluent, logical whole"),
            85: ("often ordered and linked ideas precisely, explaining reasons",
                  "consistently order and link ideas precisely, explaining reasons"),
            80: ("consistently ordered and linked ideas clearly with varied connectives",
                  "begin to order and link ideas precisely, explaining reasons"),
            75: ("sometimes ordered and linked ideas clearly with varied connectives",
                  "consistently order and link ideas clearly with varied connectives"),
            70: ("independently ordered ideas logically with common connectives",
                  "begin to order and link ideas clearly with varied connectives"),
            65: ("needed reminders to order ideas logically with common connectives",
                  "independently order ideas logically with common connectives"),
            60: ("independently ordered ideas in a simple sequence",
                  "begin to order ideas logically with common connectives"),
            55: ("listed ideas without linking them",
                  "independently order ideas in a simple sequence"),
            40: ("wrote single ideas with teacher support",
                  "order ideas in a simple sequence"),
        },
    },
    "vocabulary": {
        "buildup": {
            100: ("chose adventure vocabulary precisely to create atmosphere",
                  "choose words for their precise shade of meaning"),
            90: ("consistently chose vivid, precise adventure vocabulary for effect",
                  "choose adventure vocabulary precisely to create atmosphere"),
            85: ("often chose vivid, precise adventure vocabulary for effect",
                  "consistently choose vivid, precise adventure vocabulary for effect"),
            80: ("consistently used varied, ambitious adventure vocabulary",
                  "begin to choose vivid, precise adventure vocabulary for effect"),
            75: ("sometimes used varied, ambitious adventure vocabulary",
                  "consistently use varied, ambitious adventure vocabulary"),
            70: ("independently used adventure vocabulary from the word bank",
                  "begin to use varied, ambitious adventure vocabulary"),
            65: ("needed reminders to use adventure vocabulary from the word bank",
                  "independently use adventure vocabulary from the word bank"),
            60: ("independently used simple describing words",
                  "begin to use adventure vocabulary from the word bank"),
            55: ("used everyday words to describe events",
                  "independently use simple describing words"),
            40: ("used familiar adventure words with teacher support",
                  "use simple describing words"),
        },
        "report": {
            100: ("used technical vocabulary precisely to define and classify",
                  "vary technical terms without losing precision"),
            90: ("consistently used technical vocabulary precisely",
                  "use technical vocabulary precisely to define and classify"),
            85: ("often used technical vocabulary precisely",
                  "consistently use technical vocabulary precisely"),
            80: ("consistently used technical and formal vocabulary accurately",
                  "begin to use technical vocabulary precisely"),
            75: ("sometimes used technical and formal vocabulary accurately",
                  "consistently use technical and formal vocabulary accurately"),
            70: ("independently used topic vocabulary from the word bank",
                  "begin to use technical and formal vocabulary accurately"),
            65: ("needed reminders to use topic vocabulary from the word bank",
                  "independently use topic vocabulary from the word bank"),
            60: ("independently used simple topic words",
                  "begin to use topic vocabulary from the word bank"),
            55: ("used everyday words in place of topic vocabulary",
                  "independently use simple topic words"),
            40: ("copied key topic words with teacher support",
                  "use simple topic words"),
        },
        "both": {
            100: ("matched vocabulary precisely to each text type",
                  "choose words for their precise shade of meaning"),
            90: ("consistently chose vivid words for stories and technical terms for reports",
                  "match vocabulary precisely to each text type"),
            85: ("often chose vivid words for stories and technical terms for reports",
                  "consistently choose vivid words for stories and technical terms for reports"),
            80: ("consistently used ambitious vocabulary suited to each text type",
                  "begin to choose vivid words for stories and technical terms for reports"),
            75: ("sometimes used ambitious vocabulary suited to each text type",
                  "consistently use ambitious vocabulary suited to each text type"),
            70: ("independently used topic vocabulary from the word banks",
                  "begin to use ambitious vocabulary suited to each text type"),
            65: ("needed reminders to use topic vocabulary from the word banks",
                  "independently use topic vocabulary from the word banks"),
            60: ("independently used simple describing and topic words",
                  "begin to use topic vocabulary from the word banks"),
            55: ("used mainly everyday words",
                  "independently use simple describing and topic words"),
            40: ("copied key words from a word bank with teacher support",
                  "use simple describing and topic words"),
        },
    },
}

# ---------------------------------------------------------
# CLASSWORK AND HOMEWORK (optional next steps; use the attitude level)
# Up to MAX_HABITS can be added; they share one sentence. When two
# full statements will not fit in 499 characters, the short forms are
# used: "In addition, {p} should focus on X and Y."
# ---------------------------------------------------------
MAX_HABITS = 1

HABITS = {
    "cw_completion": {"short": "finishing classwork", "group": "Classwork", "label": "Completion", "needs": six(
        "keep extending classwork beyond the set task",
        "complete extension tasks as well as core work",
        "complete every classwork task in full",
        "finish classwork within the time given",
        "complete each class task fully with fewer reminders",
        "complete short class tasks with teacher support")},
    "cw_promptness": {"short": "starting tasks promptly", "group": "Classwork", "label": "Promptness", "needs": six(
        "continue to start every task promptly and independently",
        "keep starting tasks promptly without prompting",
        "start each task as soon as instructions are given",
        "settle quickly at the start of each task",
        "start tasks promptly with fewer reminders",
        "follow routines to start tasks promptly with teacher support")},
    "cw_quality": {"short": "classwork quality", "group": "Classwork", "label": "Quality", "needs": six(
        "keep refining classwork to an exceptional standard",
        "check classwork carefully to refine its precision",
        "proofread classwork before handing it in",
        "present classwork neatly and check it for errors",
        "take more care with the presentation of classwork",
        "complete classwork carefully with teacher support")},
    "hw_completion": {"short": "completing homework", "group": "Homework", "label": "Completion", "needs": six(
        "keep using homework to extend learning beyond the brief",
        "complete every homework task in full depth",
        "complete every part of each homework task",
        "complete all homework tasks in full",
        "complete each homework task fully",
        "complete homework tasks with home support")},
    "hw_promptness": {"short": "homework deadlines", "group": "Homework", "label": "Promptness", "needs": six(
        "continue to submit homework promptly and independently",
        "keep submitting homework promptly",
        "submit every homework task by the deadline",
        "plan time to finish homework before the deadline",
        "record homework in a planner and submit it on time",
        "use a planner to remember each homework deadline")},
    "hw_quality": {"short": "homework quality", "group": "Homework", "label": "Quality", "needs": six(
        "keep producing homework of an exceptional standard",
        "add extra depth to homework responses",
        "check homework carefully before submitting it",
        "give homework the same care as classwork",
        "take more care with the quality of homework",
        "complete homework carefully with home support")},
}
