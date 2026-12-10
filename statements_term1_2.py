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
        100: ("read demanding texts with insight beyond the expected level",
              "compare how writers achieve their purposes across texts"),
        90: ("consistently analysed texts using precise evidence",
              "read demanding texts with insight"),
        85: ("often analysed texts using precise evidence",
              "consistently analyse texts using precise evidence"),
        80: ("consistently explained ideas in texts using evidence",
              "begin to analyse texts using precise evidence"),
        75: ("sometimes explained ideas in texts using evidence",
              "consistently explain ideas in texts using evidence"),
        70: ("independently understood main ideas and some implied meanings",
              "begin to explain ideas in texts using evidence"),
        65: ("needed reminders to understand main ideas and some implied meanings",
              "independently understand main ideas and some implied meanings"),
        60: ("independently understood the main events in short texts",
              "begin to understand main ideas and some implied meanings"),
        55: ("understood simple sentences in short texts",
              "independently understand the main events in short texts"),
        40: ("followed short texts read aloud with teacher support",
              "understand simple sentences in short texts"),
    },
    "retrieval": {
        100: ("drew evidence from across a whole text",
              "apply retrieval skills to longer, unseen texts"),
        90: ("consistently answered multi-part questions with precise quotations",
              "draw evidence from across a whole text"),
        85: ("often answered multi-part questions with precise quotations",
              "consistently answer multi-part questions with precise quotations"),
        80: ("consistently retrieved explicit details using exact quotations",
              "begin to answer multi-part questions with precise quotations"),
        75: ("sometimes retrieved explicit details using exact quotations",
              "consistently retrieve explicit details using exact quotations"),
        70: ("independently located the right paragraph and retrieved details",
              "begin to retrieve explicit details using exact quotations"),
        65: ("needed reminders to locate the right paragraph and retrieve details",
              "independently locate the right paragraph and retrieve details"),
        60: ("independently found a simple named detail in a short passage",
              "begin to locate the right paragraph and retrieve details"),
        55: ("found details when shown the right paragraph",
              "independently find a simple named detail in a short passage"),
        40: ("answered simple spoken questions about a text",
              "find details when shown the right paragraph"),
    },
    "inference": {
        100: ("weighed up alternative interpretations of characters",
              "compare how different writers build tension"),
        90: ("consistently analysed how the writer builds tension, with evidence",
              "weigh up alternative interpretations of characters"),
        85: ("often analysed how the writer builds tension, with evidence",
              "consistently analyse how the writer builds tension, with evidence"),
        80: ("consistently explained what evidence shows about characters",
              "begin to analyse how the writer builds tension, with evidence"),
        75: ("sometimes explained what evidence shows about characters",
              "consistently explain what evidence shows about characters"),
        70: ("independently inferred feelings from what characters say and do",
              "begin to explain what evidence shows about characters"),
        65: ("needed reminders to infer feelings from what characters say and do",
              "independently infer feelings from what characters say and do"),
        60: ("independently identified obvious feelings using a clear clue",
              "begin to infer feelings from what characters say and do"),
        55: ("described feelings stated directly in the text",
              "independently identify obvious feelings using a clear clue"),
        40: ("talked about characters' feelings with teacher support",
              "describe feelings stated directly in the text"),
    },
    "vocab_context": {
        100: ("explored the connotations of single words and images",
              "compare how writers use language for effect"),
        90: ("consistently analysed the effect of the writer's word choices",
              "explore the connotations of single words and images"),
        85: ("often analysed the effect of the writer's word choices",
              "consistently analyse the effect of the writer's word choices"),
        80: ("consistently explained phrases in {poss} own words",
              "begin to analyse the effect of the writer's word choices"),
        75: ("sometimes explained phrases in {poss} own words",
              "consistently explain phrases in {poss} own words"),
        70: ("independently worked out word meanings from the sentence around them",
              "begin to explain phrases in {poss} own words"),
        65: ("needed reminders to work out word meanings from the sentence around them",
              "independently work out word meanings from the sentence around them"),
        60: ("independently matched new words to meanings with a dictionary",
              "begin to work out word meanings from the sentence around them"),
        55: ("recognised familiar words in context",
              "independently match new words to meanings with a dictionary"),
        40: ("learned key topic words with picture support",
              "recognise familiar words in context"),
    },
}

# Writing ladders: WRITING[skill][genre][band] = (achieved, next step)
# genre is "buildup", "report" or "both"; skills without genre wording use "both".
WRITING = {
    "general": {
        "both": {
            100: ("wrote with flair and control beyond the expected level",
                  "take creative risks for deliberate effects"),
            90: ("consistently wrote precise, well-structured pieces",
                  "write with flair and control"),
            85: ("often wrote precise, well-structured pieces",
                  "consistently write precise, well-structured pieces"),
            80: ("consistently wrote organised pieces with clear features",
                  "begin to write precise, well-structured pieces"),
            75: ("sometimes wrote organised pieces with clear features",
                  "consistently write organised pieces with clear features"),
            70: ("independently wrote pieces that included the main features",
                  "begin to write organised pieces with clear features"),
            65: ("needed reminders to write pieces that include the main features",
                  "independently write pieces that include the main features"),
            60: ("independently wrote short pieces with a clear purpose",
                  "begin to write pieces that include the main features"),
            55: ("wrote a few linked sentences on a topic",
                  "independently write short pieces with a clear purpose"),
            40: ("wrote simple sentences with teacher support",
                  "write a few linked sentences on a topic"),
        },
    },
    "features": {
        "buildup": {
            100: ("wove every build-up feature together with originality",
                  "experiment with structure to delay the climax"),
            90: ("consistently planted clues and stopped just before the climax",
                  "weave every build-up feature together"),
            85: ("often planted clues and stopped just before the climax",
                  "consistently plant clues and stop just before the climax"),
            80: ("consistently reminded the reader of the quest in a brief thought",
                  "begin to plant clues and stop just before the climax"),
            75: ("sometimes reminded the reader of the quest in a brief thought",
                  "consistently remind the reader of the quest in a brief thought"),
            70: ("independently built tension through obstacles on the journey",
                  "begin to remind the reader of the quest in a brief thought"),
            65: ("needed reminders to build tension through obstacles on the journey",
                  "independently build tension through obstacles on the journey"),
            60: ("independently moved the hero towards the challenge in sequence",
                  "begin to build tension through obstacles on the journey"),
            55: ("wrote the journey as a simple list of events",
                  "independently move the hero towards the challenge in sequence"),
            40: ("planned a journey using pictures and teacher support",
                  "write the journey as a sequence of events"),
        },
        "report": {
            100: ("shaped reports for a specific audience",
                  "judge which facts are most useful for the reader"),
            90: ("consistently kept every fact relevant to its paragraph heading",
                  "shape reports for a specific audience"),
            85: ("often kept every fact relevant to its paragraph heading",
                  "consistently keep every fact relevant to its paragraph heading"),
            80: ("consistently opened with a Define and Classify paragraph",
                  "begin to keep every fact relevant to its paragraph heading"),
            75: ("sometimes opened with a Define and Classify paragraph",
                  "consistently open with a Define and Classify paragraph"),
            70: ("independently grouped facts under clear subheadings",
                  "begin to open with a Define and Classify paragraph"),
            65: ("needed reminders to group facts under clear subheadings",
                  "independently group facts under clear subheadings"),
            60: ("independently used a title and subheadings",
                  "begin to group facts under clear subheadings"),
            55: ("wrote facts about the topic as a list",
                  "independently use a title and subheadings"),
            40: ("said facts about a topic before writing, with teacher support",
                  "write facts about the topic as a list"),
        },
        "both": {
            100: ("adapted the features of each text type with originality",
                  "experiment with the conventions of each text type"),
            90: ("consistently used the features of build-ups and reports precisely",
                  "adapt the features of each text type"),
            85: ("often used the features of build-ups and reports precisely",
                  "consistently use the features of build-ups and reports precisely"),
            80: ("consistently included the key features of build-ups and reports",
                  "begin to use the features of build-ups and reports precisely"),
            75: ("sometimes included the key features of build-ups and reports",
                  "consistently include the key features of build-ups and reports"),
            70: ("independently included the main features of each text type",
                  "begin to include the key features of build-ups and reports"),
            65: ("needed reminders to include the main features of each text type",
                  "independently include the main features of each text type"),
            60: ("independently used a planning frame to include key features",
                  "begin to include the main features of each text type"),
            55: ("used some features of each text type",
                  "independently use a planning frame to include key features"),
            40: ("used a frame to start each text type, with teacher support",
                  "use some features of each text type"),
        },
    },
    "grammar": {
        "buildup": {
            100: ("switched between past simple and continuous with control",
                  "use past continuous to build suspense before a sudden action"),
            90: ("consistently used past continuous for background, past simple for action",
                  "switch between past simple and continuous with control"),
            85: ("often used past continuous for background, past simple for action",
                  "consistently use past continuous for background, past simple for action"),
            80: ("consistently kept the whole build-up in the past tense",
                  "begin to use past continuous for background, past simple for action"),
            75: ("sometimes kept the whole build-up in the past tense",
                  "consistently keep the whole build-up in the past tense"),
            70: ("independently used the past continuous for ongoing actions",
                  "begin to keep the whole build-up in the past tense"),
            65: ("needed reminders to use the past continuous for ongoing actions",
                  "independently use the past continuous for ongoing actions"),
            60: ("independently used the past simple correctly",
                  "begin to use the past continuous for ongoing actions"),
            55: ("mixed past and present tenses within a piece",
                  "independently use the past simple correctly"),
            40: ("wrote mainly in the present tense",
                  "write events in the past tense"),
        },
        "report": {
            100: ("used the passive and zero conditional to sound authoritative",
                  "vary sentence structures for clarity and authority"),
            90: ("consistently dropped the by-phrase when the doer was unimportant",
                  "use the passive and zero conditional to sound authoritative"),
            85: ("often dropped the by-phrase when the doer was unimportant",
                  "consistently drop the by-phrase when the doer is unimportant"),
            80: ("consistently used If plus present simple for facts, without will",
                  "begin to drop the by-phrase when the doer is unimportant"),
            75: ("sometimes used If plus present simple for facts, without will",
                  "consistently use If plus present simple for facts, without will"),
            70: ("independently formed the passive with be and a past participle",
                  "begin to use If plus present simple for facts, without will"),
            65: ("needed reminders to form the passive with be and a past participle",
                  "independently form the passive with be and a past participle"),
            60: ("independently wrote facts in the present simple",
                  "begin to form the passive with be and a past participle"),
            55: ("wrote facts as sentences with mixed tenses",
                  "independently write facts in the present simple"),
            40: ("wrote facts as notes rather than sentences",
                  "write facts as full sentences"),
        },
        "both": {
            100: ("chose tense and voice deliberately for each text type",
                  "use tense and voice to control tone and suspense"),
            90: ("consistently used past tenses for effect in stories, the passive in reports",
                  "choose tense and voice deliberately for each text type"),
            85: ("often used past tenses for effect in stories, the passive in reports",
                  "consistently use past tenses for effect in stories, the passive in reports"),
            80: ("consistently kept stories in the past, used the zero conditional in reports",
                  "begin to use past tenses for effect in stories, the passive in reports"),
            75: ("sometimes kept stories in the past, used the zero conditional in reports",
                  "consistently keep stories in the past, use the zero conditional in reports"),
            70: ("independently used past continuous in stories, formed passives in reports",
                  "begin to keep stories in the past, use the zero conditional in reports"),
            65: ("needed reminders to use past continuous in stories, form passives in reports",
                  "independently use past continuous in stories, form passives in reports"),
            60: ("independently used past simple in stories, present simple in reports",
                  "begin to use past continuous in stories, form passives in reports"),
            55: ("mixed past and present tenses in stories",
                  "independently use past simple in stories, present simple in reports"),
            40: ("wrote mainly in the present tense",
                  "write stories in the past tense"),
        },
    },
    "structure": {
        "both": {
            100: ("built a fluent line of reasoning across a whole piece",
                  "vary paragraph structure for deliberate effect"),
            90: ("consistently linked paragraphs with precise connectives and reasons",
                  "build a fluent line of reasoning"),
            85: ("often linked paragraphs with precise connectives and reasons",
                  "consistently link paragraphs with precise connectives and reasons"),
            80: ("consistently explained ideas with reasons using varied connectives",
                  "begin to link paragraphs with precise connectives and reasons"),
            75: ("sometimes explained ideas with reasons using varied connectives",
                  "consistently explain ideas with reasons using varied connectives"),
            70: ("independently ordered ideas logically using common connectives",
                  "begin to explain ideas with reasons using varied connectives"),
            65: ("needed reminders to order ideas logically using common connectives",
                  "independently order ideas logically using common connectives"),
            60: ("independently sequenced ideas using time connectives",
                  "begin to order ideas logically using common connectives"),
            55: ("wrote ideas as a list without linking words",
                  "independently sequence ideas using time connectives"),
            40: ("wrote single ideas with teacher support",
                  "link ideas with and, then and because"),
        },
    },
    "vocabulary": {
        "buildup": {
            100: ("layered precise sensory vocabulary to build atmosphere",
                  "choose words for their precise shade of meaning"),
            90: ("consistently built layers of one sense with vivid vocabulary",
                  "layer precise sensory vocabulary to build atmosphere"),
            85: ("often built layers of one sense with vivid vocabulary",
                  "consistently build layers of one sense with vivid vocabulary"),
            80: ("consistently chose precise verbs to show feelings and action",
                  "begin to build layers of one sense with vivid vocabulary"),
            75: ("sometimes chose precise verbs to show feelings and action",
                  "consistently choose precise verbs to show feelings and action"),
            70: ("independently used adventure vocabulary from the word bank in context",
                  "begin to choose precise verbs to show feelings and action"),
            65: ("needed reminders to use adventure vocabulary from the word bank in context",
                  "independently use adventure vocabulary from the word bank in context"),
            60: ("independently added describing words to nouns",
                  "begin to use adventure vocabulary from the word bank in context"),
            55: ("used simple, everyday words to describe events",
                  "independently add describing words to nouns"),
            40: ("used a few familiar adventure words with teacher support",
                  "add a describing word to each noun"),
        },
        "report": {
            100: ("used precise technical terms to define and classify",
                  "vary technical terms without losing precision"),
            90: ("consistently used technical terms and factual describing words",
                  "use precise technical terms to define and classify"),
            85: ("often used technical terms and factual describing words",
                  "consistently use technical terms and factual describing words"),
            80: ("consistently kept facts accurate with words such as generally",
                  "begin to use technical terms and factual describing words"),
            75: ("sometimes kept facts accurate with words such as generally",
                  "consistently keep facts accurate with words such as generally"),
            70: ("independently replaced informal words with formal topic vocabulary",
                  "begin to keep facts accurate with words such as generally"),
            65: ("needed reminders to replace informal words with formal topic vocabulary",
                  "independently replace informal words with formal topic vocabulary"),
            60: ("independently used topic words from the word bank",
                  "begin to replace informal words with formal topic vocabulary"),
            55: ("used everyday words in place of topic vocabulary",
                  "independently use topic words from the word bank"),
            40: ("copied key topic words with teacher support",
                  "use topic words from the word bank"),
        },
        "both": {
            100: ("matched vocabulary precisely to each text type",
                  "choose words for their precise shade of meaning"),
            90: ("consistently used vivid words in stories and technical terms in reports",
                  "match vocabulary precisely to each text type"),
            85: ("often used vivid words in stories and technical terms in reports",
                  "consistently use vivid words in stories and technical terms in reports"),
            80: ("consistently used precise verbs in stories and formal words in reports",
                  "begin to use vivid words in stories and technical terms in reports"),
            75: ("sometimes used precise verbs in stories and formal words in reports",
                  "consistently use precise verbs in stories and formal words in reports"),
            70: ("independently used topic vocabulary from the word banks in context",
                  "begin to use precise verbs in stories and formal words in reports"),
            65: ("needed reminders to use topic vocabulary from the word banks in context",
                  "independently use topic vocabulary from the word banks in context"),
            60: ("independently added describing words to nouns in stories and reports",
                  "begin to use topic vocabulary from the word banks in context"),
            55: ("used mainly everyday words in both text types",
                  "independently add describing words to nouns in stories and reports"),
            40: ("copied key words from a word bank with teacher support",
                  "use topic words from the word banks"),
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
