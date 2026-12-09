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
#     reasoning); spelling and vocabulary.
#   The teacher ticks which skills are strengths and which is the next step,
#   each with its own grade. Nothing is chosen at random: the sentence names
#   only the ticked skills, the genre wording follows the choice, and when
#   one genre is stronger the next step targets the other genre.
#   Overall effort closes the comment.
#
# LADDERS (same rule as the inference ladder agreed with the teacher)
#   100 extension | 90 consistently T1 | 85 usually T1 | 80 consistently T2 |
#   75 usually T2 | 70 independently T3 | 65 needed reminders to T3 |
#   60 independently T4 | 55 began to T4 | 40 worked with an adult to T4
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
    "writing": ["In writing, {p}", "In {poss} writing, {p}"],
}
target_leads = ["Next term, {p} should", "Next, {p} should", "To progress, {p} should"]
bridge_leads = ["To build on this, {p} should", "To improve, {p} should"]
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
    40: ["made progress with regular adult support", "responded well to close guidance"],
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
        "spelling_vocab": "Spelling and vocabulary"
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
        85: ("usually analysed texts using precise evidence",
              "consistently analyse texts using precise evidence"),
        80: ("consistently explained ideas in texts using evidence",
              "analyse texts using precise evidence"),
        75: ("usually explained ideas in texts using evidence",
              "consistently explain ideas in texts using evidence"),
        70: ("independently understood main ideas and some implied meanings",
              "explain ideas in texts using evidence"),
        65: ("needed reminders to understand main ideas and some implied meanings",
              "independently understand main ideas and some implied meanings"),
        60: ("independently understood the main events in short texts",
              "understand main ideas and some implied meanings"),
        55: ("began to understand the main events in short texts",
              "independently understand the main events in short texts"),
        40: ("worked with an adult to understand the main events in short texts",
              "begin to understand the main events in short texts"),
    },
    "retrieval": {
        100: ("drew evidence from across a whole text",
              "apply retrieval skills to longer, unseen texts"),
        90: ("consistently answered multi-part questions with precise quotations",
              "draw evidence from across a whole text"),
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
        60: ("independently found a simple named detail in a short passage",
              "locate the right paragraph and retrieve details"),
        55: ("began to find a simple named detail in a short passage",
              "independently find a simple named detail in a short passage"),
        40: ("worked with an adult to find a simple named detail in a short passage",
              "begin to find a simple named detail in a short passage"),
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
              "compare how writers use language for effect"),
        90: ("consistently analysed the effect of the writer's word choices",
              "explore the connotations of single words and images"),
        85: ("usually analysed the effect of the writer's word choices",
              "consistently analyse the effect of the writer's word choices"),
        80: ("consistently explained phrases in {poss} own words",
              "analyse the effect of the writer's word choices"),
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
            85: ("usually wrote precise, well-structured pieces",
                  "consistently write precise, well-structured pieces"),
            80: ("consistently wrote organised pieces with clear features",
                  "write precise, well-structured pieces"),
            75: ("usually wrote organised pieces with clear features",
                  "consistently write organised pieces with clear features"),
            70: ("independently wrote pieces that included the main features",
                  "write organised pieces with clear features"),
            65: ("needed reminders to write pieces that include the main features",
                  "independently write pieces that include the main features"),
            60: ("independently wrote short pieces with a clear purpose",
                  "write pieces that include the main features"),
            55: ("began to write short pieces with a clear purpose",
                  "independently write short pieces with a clear purpose"),
            40: ("worked with an adult to write short pieces with a clear purpose",
                  "begin to write short pieces with a clear purpose"),
        },
    },
    "features": {
        "buildup": {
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
        "report": {
            100: ("shaped reports for a specific audience",
                  "judge which facts are most useful for the reader"),
            90: ("consistently kept every fact relevant to its paragraph heading",
                  "shape reports for a specific audience"),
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
        "both": {
            100: ("adapted the features of each text type with originality",
                  "experiment with the conventions of each text type"),
            90: ("consistently used the features of build-ups and reports precisely",
                  "adapt the features of each text type"),
            85: ("usually used the features of build-ups and reports precisely",
                  "consistently use the features of build-ups and reports precisely"),
            80: ("consistently included the key features of build-ups and reports",
                  "use the features of build-ups and reports precisely"),
            75: ("usually included the key features of build-ups and reports",
                  "consistently include the key features of build-ups and reports"),
            70: ("independently included the main features of each text type",
                  "include the key features of build-ups and reports"),
            65: ("needed reminders to include the main features of each text type",
                  "independently include the main features of each text type"),
            60: ("independently used a planning frame to include key features",
                  "include the main features of each text type"),
            55: ("began to use a planning frame to include key features",
                  "independently use a planning frame to include key features"),
            40: ("worked with an adult to use a planning frame to include key features",
                  "begin to use a planning frame to include key features"),
        },
    },
    "grammar": {
        "buildup": {
            100: ("controlled narrative tenses to shift time with ease",
                  "use tense shifts deliberately for flashback and suspense"),
            90: ("consistently used the past perfect and past progressive for effect",
                  "control narrative tenses to shift time"),
            85: ("usually used the past perfect and past progressive for effect",
                  "consistently use the past perfect and past progressive for effect"),
            80: ("consistently kept narrative tenses consistent across a build-up",
                  "use the past perfect and past progressive for effect"),
            75: ("usually kept narrative tenses consistent across a build-up",
                  "consistently keep narrative tenses consistent across a build-up"),
            70: ("independently used the simple past correctly in narrative",
                  "keep narrative tenses consistent across a build-up"),
            65: ("needed reminders to use the simple past correctly in narrative",
                  "independently use the simple past correctly in narrative"),
            60: ("independently used the past tense in simple sentences",
                  "use the simple past correctly in narrative"),
            55: ("began to use the past tense in simple sentences",
                  "independently use the past tense in simple sentences"),
            40: ("worked with an adult to use the past tense in simple sentences",
                  "begin to use the past tense in simple sentences"),
        },
        "report": {
            100: ("combined the passive and zero conditional fluently",
                  "vary sentence structures for clarity and authority"),
            90: ("consistently used the passive and zero conditional accurately",
                  "combine the passive and zero conditional fluently"),
            85: ("usually used the passive and zero conditional accurately",
                  "consistently use the passive and zero conditional accurately"),
            80: ("consistently used the zero conditional to explain facts",
                  "use the passive and zero conditional accurately"),
            75: ("usually used the zero conditional to explain facts",
                  "consistently use the zero conditional to explain facts"),
            70: ("independently formed the passive with be and a past participle",
                  "use the zero conditional to explain facts"),
            65: ("needed reminders to form the passive with be and a past participle",
                  "independently form the passive with be and a past participle"),
            60: ("independently wrote facts in the present tense",
                  "form the passive with be and a past participle"),
            55: ("began to write facts in the present tense",
                  "independently write facts in the present tense"),
            40: ("worked with an adult to write facts in the present tense",
                  "begin to write facts in the present tense"),
        },
        "both": {
            100: ("switched between narrative and report grammar with ease",
                  "choose grammar deliberately to suit each text type"),
            90: ("consistently used narrative tenses and the passive accurately",
                  "switch between narrative and report grammar"),
            85: ("usually used narrative tenses and the passive accurately",
                  "consistently use narrative tenses and the passive accurately"),
            80: ("consistently kept tenses consistent in stories and reports",
                  "use narrative tenses and the passive accurately"),
            75: ("usually kept tenses consistent in stories and reports",
                  "consistently keep tenses consistent in stories and reports"),
            70: ("independently used the past in stories and the present in reports",
                  "keep tenses consistent in stories and reports"),
            65: ("needed reminders to use the past in stories and the present in reports",
                  "independently use the past in stories and the present in reports"),
            60: ("independently used simple past and present tenses",
                  "use the past in stories and the present in reports"),
            55: ("began to use simple past and present tenses",
                  "independently use simple past and present tenses"),
            40: ("worked with an adult to use simple past and present tenses",
                  "begin to use simple past and present tenses"),
        },
    },
    "structure": {
        "both": {
            100: ("built a fluent line of reasoning across a whole piece",
                  "vary paragraph structure for deliberate effect"),
            90: ("consistently linked paragraphs with precise connectives and reasons",
                  "build a fluent line of reasoning"),
            85: ("usually linked paragraphs with precise connectives and reasons",
                  "consistently link paragraphs with precise connectives and reasons"),
            80: ("consistently explained ideas with reasons using varied connectives",
                  "link paragraphs with precise connectives and reasons"),
            75: ("usually explained ideas with reasons using varied connectives",
                  "consistently explain ideas with reasons using varied connectives"),
            70: ("independently ordered ideas logically using common connectives",
                  "explain ideas with reasons using varied connectives"),
            65: ("needed reminders to order ideas logically using common connectives",
                  "independently order ideas logically using common connectives"),
            60: ("independently sequenced ideas using time connectives",
                  "order ideas logically using common connectives"),
            55: ("began to sequence ideas using time connectives",
                  "independently sequence ideas using time connectives"),
            40: ("worked with an adult to sequence ideas using time connectives",
                  "begin to sequence ideas using time connectives"),
        },
    },
    "spelling_vocab": {
        "both": {
            100: ("used ambitious vocabulary precisely, spelled accurately",
                  "choose words for their precise shade of meaning"),
            90: ("consistently spelled ambitious topic vocabulary accurately",
                  "use ambitious vocabulary precisely"),
            85: ("usually spelled ambitious topic vocabulary accurately",
                  "consistently spell ambitious topic vocabulary accurately"),
            80: ("consistently used varied vocabulary with mostly accurate spelling",
                  "spell ambitious topic vocabulary accurately"),
            75: ("usually used varied vocabulary with mostly accurate spelling",
                  "consistently use varied vocabulary with accurate spelling"),
            70: ("independently spelled common words accurately and tried new words",
                  "use varied vocabulary with accurate spelling"),
            65: ("needed reminders to spell common words accurately and try new words",
                  "independently spell common words accurately and try new words"),
            60: ("independently spelled high-frequency words correctly",
                  "spell common words accurately and try new words"),
            55: ("began to spell high-frequency words correctly",
                  "independently spell high-frequency words correctly"),
            40: ("worked with an adult to spell high-frequency words correctly",
                  "begin to spell high-frequency words correctly"),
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
