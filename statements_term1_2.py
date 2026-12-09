# =========================================================
# statements_term1_2.py
# Year 7 English  |  Term 1.2  |  Comment bank (version 9)
# Text banks only. No app logic lives in this file.
#
# Written from the Term 1.2 teaching guides:
#   Reading: Find facts / Explain meaning / Use evidence; dictionary
#            work; similes, personification and the senses; the
#            writer's purpose and attitude in non-fiction accounts.
#   Writing: quest build-up (reminding the reader of the quest in a
#            brief thought, planting a sensory clue, seven layers of one
#            sense, dialogue and action before the climax, colon lists
#            with count sentences, hyphenated adjectives, possessive
#            phrases and semicolons) and non-chronological reports
#            (Define and Classify, relevant facts, colon after a complete
#            point, Oxford comma, parallel structure, passive voice,
#            zero conditional, signposts).
#
# STRUCTURE
#   STATEMENTS[area][genre]["criteria"][criterion][band] =
#       (achievement, next step)
#   Bands: 100 (beyond expectations), 90, 85, 80, 75, 70, 65, 60, 55, 40.
#   Each criterion has four skill tiers from the guides, ordered by demand
#   (plus an extension skill at 100). Each tier spans two bands: the upper
#   band does it consistently or independently, the lower band in most
#   tasks, with reminders or with guidance. The next step is the band above. Achievement follows "In reading, she";
#   next step follows "she should". {poss} = his / her / their.
#
# THE COMMENT (original structure)
#   attitude  ->  reading  ->  writing  ->  next steps  ->  closer
#   Reading / writing sentence: the strongest graded criterion in each
#   genre. Next step: the weakest graded criterion in each area, unless
#   the teacher picks one.
# =========================================================

TERM_ID = "term1_2"
TERM_LABEL = "Term 1.2"
TARGET_CHARS = 499

BANDS = [100, 90, 85, 80, 75, 70, 65, 60, 55, 40]
BAND_LABELS = {100: "Beyond expectations"}

# Six broad levels, used only for the classwork and homework bank.
LEVELS = ["exceeding", "excelling", "strong", "secure", "developing", "emerging"]


def six(*items):
    assert len(items) == 6, items
    return dict(zip(LEVELS, items))


def habit_level(band):
    for cut, lvl in ((95, "exceeding"), (85, "excelling"), (75, "strong"), (65, "secure"), (55, "developing")):
        if band >= cut:
            return lvl
    return "emerging"


opening_phrases = ["This term,", "In Term 1.2,", "Over this term,"]
area_leads = {
    "reading": ["In reading, {p}", "When reading, {p}"],
    "writing": ["In writing, {p}", "In {poss} writing, {p}"],
}
target_leads = ["Next term, {p} should", "To progress further, {p} should", "Moving forward, {p} should"]
bridge_leads = ["To build on this, {p} should", "To keep improving, {p} should"]
closer_bank = [
    "Well done on the progress made this term.",
    "Revising regularly will help secure these gains.",
    "There is a firm foundation to build on next term.",
]
STRUCTURE_FRAMES = {
    "A": {"label": "Separate next steps, closer", "targets": "separate", "closer": True},
    "B": {"label": "Joined next steps, closer", "targets": "joined", "closer": True},
    "C": {"label": "Bridged next steps, no closer", "targets": "bridge", "closer": False},
}

AREAS = {"reading": {"label": "Reading"}, "writing": {"label": "Writing"}}
CRITERIA = {
    "reading": {"retrieval": "Retrieval", "inference": "Inference", "vocab_context": "Vocabulary in context"},
    "writing": {"features": "Features", "vocabulary": "Vocabulary", "grammar": "Grammar"},
}

# Attitude to learning (follows "{opening} {name} ")
attitude_bank = {
    100: ["worked well beyond the expected level with curiosity and independence", "showed exceptional drive, often extending tasks beyond the brief"],
    90: ["brought outstanding enthusiasm and curiosity to every lesson", "showed exceptional drive and took real pride in every task"],
    85: ["showed excellent commitment and rarely needed prompting", "worked with real dedication and took pride in every task"],
    80: ["showed a confident, positive attitude throughout the term", "approached learning with assurance and a willingness to try"],
    75: ["worked reliably and engaged well with tasks", "showed consistent effort and contributed willingly"],
    70: ["showed a good attitude and responded well to guidance", "engaged sensibly with tasks and improved when focused"],
    65: ["grew in confidence with encouragement and made steady progress", "responded positively to support and improved over the term"],
    60: ["engaged well when tasks were clearly structured", "worked best with a clear framework and support nearby"],
    55: ["showed good effort on familiar, structured tasks", "did best on structured activities and grew in focus"],
    40: ["made the most progress with regular adult support", "responded well to close guidance and began to focus for longer"],
}

# Achievement and next step for every criterion, genre and band.
STATEMENTS = {
    "reading": {
        "fiction": {"label": "Adventure fiction", "criteria": {
            "retrieval": {
                100: ("drew evidence from across a whole story independently",
                      "apply retrieval skills to longer, unseen stories"),
                90: ("consistently answered multi-part questions with precise quotations",
                      "draw evidence from across a whole story"),
                85: ("usually answered multi-part questions with precise quotations",
                      "consistently answer multi-part questions with precise quotations"),
                80: ("consistently retrieved explicit details using exact quotations",
                      "answer multi-part questions with precise quotations"),
                75: ("usually retrieved explicit details using exact quotations",
                      "consistently retrieve explicit details using exact quotations"),
                70: ("independently located the right paragraph and retrieved details",
                      "retrieve explicit details using exact quotations"),
                65: ("needed reminders to locate the right paragraph and retrieve details",
                      "independently locate the right paragraph and retrieve details"),
                60: ("independently found a simple named detail in a short extract",
                      "locate the right paragraph and retrieve details"),
                55: ("began to find a simple named detail in a short extract",
                      "independently find a simple named detail in a short extract"),
                40: ("worked with an adult to find a simple named detail in a short extract",
                      "begin to find a simple named detail in a short extract"),
            },
            "inference": {
                100: ("weighed up alternative interpretations of characters",
                      "compare how different writers build tension"),
                90: ("consistently analysed how the writer builds tension, with evidence",
                      "weigh up alternative interpretations of characters"),
                85: ("usually analysed how the writer builds tension, with evidence",
                      "consistently analyse how the writer builds tension, with evidence"),
                80: ("consistently explained what evidence shows about characters",
                      "analyse how the writer builds tension, with evidence"),
                75: ("usually explained what evidence shows about characters",
                      "consistently explain what evidence shows about characters"),
                70: ("independently inferred feelings from what characters say and do",
                      "explain what evidence shows about characters"),
                65: ("needed reminders to infer feelings from what characters say and do",
                      "independently infer feelings from what characters say and do"),
                60: ("independently identified obvious feelings using a clear clue",
                      "infer feelings from what characters say and do"),
                55: ("began to identify obvious feelings using a clear clue",
                      "independently identify obvious feelings using a clear clue"),
                40: ("worked with an adult to identify obvious feelings using a clear clue",
                      "begin to identify obvious feelings using a clear clue"),
            },
            "vocab_context": {
                100: ("explored the connotations of single words and images",
                      "compare how writers use imagery for effect"),
                90: ("consistently analysed the effect of similes and personification",
                      "explore the connotations of single words and images"),
                85: ("usually analysed the effect of similes and personification",
                      "consistently analyse the effect of similes and personification"),
                80: ("consistently explained phrases in {poss} own words",
                      "analyse the effect of similes and personification"),
                75: ("usually explained phrases in {poss} own words",
                      "consistently explain phrases in {poss} own words"),
                70: ("independently worked out word meanings from the sentence around them",
                      "explain phrases in {poss} own words"),
                65: ("needed reminders to work out word meanings from the sentence around them",
                      "independently work out word meanings from the sentence around them"),
                60: ("independently matched new words to meanings with a dictionary",
                      "work out word meanings from the sentence around them"),
                55: ("began to match new words to meanings with a dictionary",
                      "independently match new words to meanings with a dictionary"),
                40: ("worked with an adult to match new words to meanings with a dictionary",
                      "begin to match new words to meanings with a dictionary"),
            },
        }},
        "nonfiction": {"label": "Non-fiction", "criteria": {
            "retrieval": {
                100: ("drew facts together from across a demanding account",
                      "apply retrieval skills to unfamiliar historical texts"),
                90: ("consistently retrieved precise facts from older, formal language",
                      "draw facts together from across a demanding account"),
                85: ("usually retrieved precise facts from older, formal language",
                      "consistently retrieve precise facts from older, formal language"),
                80: ("consistently answered factual questions quoting exact words",
                      "retrieve precise facts from older, formal language"),
                75: ("usually answered factual questions quoting exact words",
                      "consistently answer factual questions quoting exact words"),
                70: ("independently scanned to locate names, places and numbers",
                      "answer factual questions quoting exact words"),
                65: ("needed reminders to scan to locate names, places and numbers",
                      "independently scan to locate names, places and numbers"),
                60: ("independently found a simple fact in a short paragraph",
                      "scan to locate names, places and numbers"),
                55: ("began to find a simple fact in a short paragraph",
                      "independently find a simple fact in a short paragraph"),
                40: ("worked with an adult to find a simple fact in a short paragraph",
                      "begin to find a simple fact in a short paragraph"),
            },
            "inference": {
                100: ("evaluated how reliable and balanced an account is",
                      "compare viewpoints across different accounts"),
                90: ("consistently explained how the writer shapes our view of a person",
                      "evaluate how reliable and balanced an account is"),
                85: ("usually explained how the writer shapes our view of a person",
                      "consistently explain how the writer shapes our view of a person"),
                80: ("consistently made a point about a person and linked it to evidence",
                      "explain how the writer shapes our view of a person"),
                75: ("usually made a point about a person and linked it to evidence",
                      "consistently make a point about a person and link it to evidence"),
                70: ("independently explained reasons for events using details",
                      "make a point about a person and link it to evidence"),
                65: ("needed reminders to explain reasons for events using details",
                      "independently explain reasons for events using details"),
                60: ("independently said what the writer thinks using one clear clue",
                      "explain reasons for events using details"),
                55: ("began to say what the writer thinks using one clear clue",
                      "independently say what the writer thinks using one clear clue"),
                40: ("worked with an adult to say what the writer thinks using one clear clue",
                      "begin to say what the writer thinks using one clear clue"),
            },
            "vocab_context": {
                100: ("explained how formal vocabulary creates the writer's voice",
                      "compare how formal and informal language affect tone"),
                90: ("consistently explained comparisons and formal phrases precisely",
                      "explain how formal vocabulary creates the writer's voice"),
                85: ("usually explained comparisons and formal phrases precisely",
                      "consistently explain comparisons and formal phrases precisely"),
                80: ("consistently explained formal phrases in {poss} own words",
                      "explain comparisons and formal phrases precisely"),
                75: ("usually explained formal phrases in {poss} own words",
                      "consistently explain formal phrases in {poss} own words"),
                70: ("independently worked out formal words using context and word parts",
                      "explain formal phrases in {poss} own words"),
                65: ("needed reminders to work out formal words using context and word parts",
                      "independently work out formal words using context and word parts"),
                60: ("independently matched formal words to meanings with a dictionary",
                      "work out formal words using context and word parts"),
                55: ("began to match formal words to meanings with a dictionary",
                      "independently match formal words to meanings with a dictionary"),
                40: ("worked with an adult to match formal words to meanings with a dictionary",
                      "begin to match formal words to meanings with a dictionary"),
            },
        }},
    },
    "writing": {
        "quest": {"label": "Quest build-up", "criteria": {
            "features": {
                100: ("wove every build-up feature together with originality",
                      "experiment with structure to delay the climax"),
                90: ("consistently planted clues and stopped just before the climax",
                      "weave every build-up feature together"),
                85: ("usually planted clues and stopped just before the climax",
                      "consistently plant clues and stop just before the climax"),
                80: ("consistently reminded the reader of the quest in a brief thought",
                      "plant clues and stop just before the climax"),
                75: ("usually reminded the reader of the quest in a brief thought",
                      "consistently remind the reader of the quest in a brief thought"),
                70: ("independently built tension through obstacles on the journey",
                      "remind the reader of the quest in a brief thought"),
                65: ("needed reminders to build tension through obstacles on the journey",
                      "independently build tension through obstacles on the journey"),
                60: ("independently moved the hero towards the challenge in sequence",
                      "build tension through obstacles on the journey"),
                55: ("began to move the hero towards the challenge in sequence",
                      "independently move the hero towards the challenge in sequence"),
                40: ("worked with an adult to move the hero towards the challenge in sequence",
                      "begin to move the hero towards the challenge in sequence"),
            },
            "vocabulary": {
                100: ("built seven increasingly disturbing layers of one sense",
                      "choose words for their precise shade of meaning"),
                90: ("consistently layered one sense into a vivid chain of images",
                      "build seven increasingly disturbing layers of one sense"),
                85: ("usually layered one sense into a vivid chain of images",
                      "consistently layer one sense into a vivid chain of images"),
                80: ("consistently showed feelings through actions and body language",
                      "layer one sense into a vivid chain of images"),
                75: ("usually showed feelings through actions and body language",
                      "consistently show feelings through actions and body language"),
                70: ("independently chose precise verbs and describing words",
                      "show feelings through actions and body language"),
                65: ("needed reminders to choose precise verbs and describing words",
                      "independently choose precise verbs and describing words"),
                60: ("independently used adventure words from a word bank",
                      "choose precise verbs and describing words"),
                55: ("began to use adventure words from a word bank",
                      "independently use adventure words from a word bank"),
                40: ("worked with an adult to use adventure words from a word bank",
                      "begin to use adventure words from a word bank"),
            },
            "grammar": {
                100: ("varied sentences and punctuation to control pace",
                      "use structure and punctuation to delay the climax"),
                90: ("consistently built colon lists with hyphenated adjectives and a semicolon",
                      "vary sentences and punctuation to control pace"),
                85: ("usually built colon lists with hyphenated adjectives and a semicolon",
                      "consistently build colon lists with hyphenated adjectives and a semicolon"),
                80: ("consistently ordered colon lists from least to most alarming",
                      "build colon lists with hyphenated adjectives and a semicolon"),
                75: ("usually ordered colon lists from least to most alarming",
                      "consistently order colon lists from least to most alarming"),
                70: ("independently used a colon after a count sentence to start a list",
                      "order colon lists from least to most alarming"),
                65: ("needed reminders to use a colon after a count sentence to start a list",
                      "independently use a colon after a count sentence to start a list"),
                60: ("independently wrote a list with commas after a short hint sentence",
                      "use a colon after a count sentence to start a list"),
                55: ("began to write a list with commas after a short hint sentence",
                      "independently write a list with commas after a short hint sentence"),
                40: ("worked with an adult to write a list with commas after a short hint sentence",
                      "begin to write a list with commas after a short hint sentence"),
            },
        }},
        "report": {"label": "Non-chronological report", "criteria": {
            "features": {
                100: ("shaped the report for a specific audience",
                      "judge which facts are most useful for the reader"),
                90: ("consistently kept every fact relevant to its paragraph heading",
                      "shape the report for a specific audience"),
                85: ("usually kept every fact relevant to its paragraph heading",
                      "consistently keep every fact relevant to its paragraph heading"),
                80: ("consistently opened with a Define and Classify paragraph",
                      "keep every fact relevant to its paragraph heading"),
                75: ("usually opened with a Define and Classify paragraph",
                      "consistently open with a Define and Classify paragraph"),
                70: ("independently grouped facts under clear subheadings",
                      "open with a Define and Classify paragraph"),
                65: ("needed reminders to group facts under clear subheadings",
                      "independently group facts under clear subheadings"),
                60: ("independently used a title and subheadings",
                      "group facts under clear subheadings"),
                55: ("began to use a title and subheadings",
                      "independently use a title and subheadings"),
                40: ("worked with an adult to use a title and subheadings",
                      "begin to use a title and subheadings"),
            },
            "vocabulary": {
                100: ("used precise terms to define and classify",
                      "vary technical terms without losing precision"),
                90: ("consistently used technical terms and factual describing words",
                      "use precise terms to define and classify"),
                85: ("usually used technical terms and factual describing words",
                      "consistently use technical terms and factual describing words"),
                80: ("consistently kept an impersonal, formal tone",
                      "use technical terms and factual describing words"),
                75: ("usually kept an impersonal, formal tone",
                      "consistently keep an impersonal, formal tone"),
                70: ("independently replaced informal words with topic vocabulary",
                      "keep an impersonal, formal tone"),
                65: ("needed reminders to replace informal words with topic vocabulary",
                      "independently replace informal words with topic vocabulary"),
                60: ("independently used topic words from a word bank",
                      "replace informal words with topic vocabulary"),
                55: ("began to use topic words from a word bank",
                      "independently use topic words from a word bank"),
                40: ("worked with an adult to use topic words from a word bank",
                      "begin to use topic words from a word bank"),
            },
            "grammar": {
                100: ("combined colons, the passive and the zero conditional with ease",
                      "vary sentence structures for clarity and authority"),
                90: ("consistently used the passive and zero conditional accurately",
                      "combine colons, the passive and the zero conditional with ease"),
                85: ("usually used the passive and zero conditional accurately",
                      "consistently use the passive and zero conditional accurately"),
                80: ("consistently kept parallel structure in colon lists of facts",
                      "use the passive and zero conditional accurately"),
                75: ("usually kept parallel structure in colon lists of facts",
                      "consistently keep parallel structure in colon lists of facts"),
                70: ("independently used a colon after a complete point to list facts",
                      "keep parallel structure in colon lists of facts"),
                65: ("needed reminders to use a colon after a complete point to list facts",
                      "independently use a colon after a complete point to list facts"),
                60: ("independently joined facts with and, but and because",
                      "use a colon after a complete point to list facts"),
                55: ("began to join facts with and, but and because",
                      "independently join facts with and, but and because"),
                40: ("worked with an adult to join facts with and, but and because",
                      "begin to join facts with and, but and because"),
            },
        }},
    },
}

# ---------------------------------------------------------
# CLASSWORK AND HOMEWORK (optional next steps; use the attitude level)
# Up to MAX_HABITS can be added; they share one sentence. When two
# full statements will not fit in 499 characters, the short forms are
# used: "In addition, {p} should focus on X and Y."
# ---------------------------------------------------------
MAX_HABITS = 2

HABITS = {
    "cw_completion": {"short": "finishing classwork", "group": "Classwork", "label": "Completion", "needs": six(
        "keep extending classwork beyond the set task",
        "complete extension tasks as well as core work",
        "complete every classwork task in full",
        "finish classwork within the time given",
        "complete each class task fully with fewer reminders",
        "complete short class tasks with adult support")},
    "cw_promptness": {"short": "starting tasks promptly", "group": "Classwork", "label": "Promptness", "needs": six(
        "continue to start every task promptly and independently",
        "keep starting tasks promptly without prompting",
        "start each task as soon as instructions are given",
        "settle quickly at the start of each task",
        "start tasks promptly with fewer reminders",
        "follow routines to start tasks promptly with support")},
    "cw_quality": {"short": "classwork quality", "group": "Classwork", "label": "Quality", "needs": six(
        "keep refining classwork to an exceptional standard",
        "check classwork carefully to refine its precision",
        "proofread classwork before handing it in",
        "present classwork neatly and check it for errors",
        "take more care with the presentation of classwork",
        "complete classwork carefully with adult support")},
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
