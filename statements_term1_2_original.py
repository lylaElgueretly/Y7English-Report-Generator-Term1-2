# statements_term1_2.py  (original-logic version)
# Year 7 English | Term 1.2
# Same format as the original end of year statements.py: one bank per
# section, a list of variants per band. The app picks one variant at random
# and "Another version" picks a different combination.
#
# The statements are the SAME descending skill ladders as the main version
# (statements_term1_2.py in the main app): each band's list holds that band's
# statement for every criterion and genre, so whichever variant is picked,
# it is at the right level.
#   reading: adventure fiction and non-fiction x retrieval, inference,
#            vocabulary in context (6 variants per band)
#   writing: quest build-up and non-chronological report x features,
#            vocabulary, grammar (6 variants per band)
# Bands: 100 (beyond expectations), 90, 85, 80, 75, 70, 65, 60, 55, 40.
# Reading / writing statements follow "In reading, she"; targets follow
# "she should". {poss} = his / her / their.

BANDS = [100, 90, 85, 80, 75, 70, 65, 60, 55, 40]

opening_phrases = ["This term,", "In Term 1.2,", "In English this term,"]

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

reading_bank = {
    100: [
        "drew evidence from across a whole story independently",
        "weighed up alternative interpretations of characters",
        "explored the connotations of single words and images",
        "drew facts together from across a demanding account",
        "evaluated how reliable and balanced an account is",
        "explained how formal vocabulary creates the writer's voice",
    ],
    90: [
        "consistently answered multi-part questions with precise quotations",
        "consistently analysed how the writer builds tension, with evidence",
        "consistently analysed the effect of similes and personification",
        "consistently retrieved precise facts from older, formal language",
        "consistently explained how the writer shapes our view of a person",
        "consistently explained comparisons and formal phrases precisely",
    ],
    85: [
        "usually answered multi-part questions with precise quotations",
        "usually analysed how the writer builds tension, with evidence",
        "usually analysed the effect of similes and personification",
        "usually retrieved precise facts from older, formal language",
        "usually explained how the writer shapes our view of a person",
        "usually explained comparisons and formal phrases precisely",
    ],
    80: [
        "consistently retrieved explicit details using exact quotations",
        "consistently explained what evidence shows about characters",
        "consistently explained phrases in {poss} own words",
        "consistently answered factual questions quoting exact words",
        "consistently made a point about a person and linked it to evidence",
        "consistently explained formal phrases in {poss} own words",
    ],
    75: [
        "usually retrieved explicit details using exact quotations",
        "usually explained what evidence shows about characters",
        "usually explained phrases in {poss} own words",
        "usually answered factual questions quoting exact words",
        "usually made a point about a person and linked it to evidence",
        "usually explained formal phrases in {poss} own words",
    ],
    70: [
        "independently located the right paragraph and retrieved details",
        "independently inferred feelings from what characters say and do",
        "independently worked out word meanings from the sentence around them",
        "independently scanned to locate names, places and numbers",
        "independently explained reasons for events using details",
        "independently worked out formal words using context and word parts",
    ],
    65: [
        "needed reminders to locate the right paragraph and retrieve details",
        "needed reminders to infer feelings from what characters say and do",
        "needed reminders to work out word meanings from the sentence around them",
        "needed reminders to scan to locate names, places and numbers",
        "needed reminders to explain reasons for events using details",
        "needed reminders to work out formal words using context and word parts",
    ],
    60: [
        "independently found a simple named detail in a short extract",
        "independently identified obvious feelings using a clear clue",
        "independently matched new words to meanings with a dictionary",
        "independently found a simple fact in a short paragraph",
        "independently said what the writer thinks using one clear clue",
        "independently matched formal words to meanings with a dictionary",
    ],
    55: [
        "began to find a simple named detail in a short extract",
        "began to identify obvious feelings using a clear clue",
        "began to match new words to meanings with a dictionary",
        "began to find a simple fact in a short paragraph",
        "began to say what the writer thinks using one clear clue",
        "began to match formal words to meanings with a dictionary",
    ],
    40: [
        "worked with an adult to find a simple named detail in a short extract",
        "worked with an adult to identify obvious feelings using a clear clue",
        "worked with an adult to match new words to meanings with a dictionary",
        "worked with an adult to find a simple fact in a short paragraph",
        "worked with an adult to say what the writer thinks using one clear clue",
        "worked with an adult to match formal words to meanings with a dictionary",
    ],
}

writing_bank = {
    100: [
        "wove every build-up feature together with originality",
        "built seven increasingly disturbing layers of one sense",
        "varied sentences and punctuation to control pace",
        "shaped the report for a specific audience",
        "used precise terms to define and classify",
        "combined colons, the passive and the zero conditional with ease",
    ],
    90: [
        "consistently planted clues and stopped just before the climax",
        "consistently layered one sense into a vivid chain of images",
        "consistently built colon lists with hyphenated adjectives and a semicolon",
        "consistently kept every fact relevant to its paragraph heading",
        "consistently used technical terms and factual describing words",
        "consistently used the passive and zero conditional accurately",
    ],
    85: [
        "usually planted clues and stopped just before the climax",
        "usually layered one sense into a vivid chain of images",
        "usually built colon lists with hyphenated adjectives and a semicolon",
        "usually kept every fact relevant to its paragraph heading",
        "usually used technical terms and factual describing words",
        "usually used the passive and zero conditional accurately",
    ],
    80: [
        "consistently reminded the reader of the quest in a brief thought",
        "consistently showed feelings through actions and body language",
        "consistently ordered colon lists from least to most alarming",
        "consistently opened with a Define and Classify paragraph",
        "consistently kept an impersonal, formal tone",
        "consistently kept parallel structure in colon lists of facts",
    ],
    75: [
        "usually reminded the reader of the quest in a brief thought",
        "usually showed feelings through actions and body language",
        "usually ordered colon lists from least to most alarming",
        "usually opened with a Define and Classify paragraph",
        "usually kept an impersonal, formal tone",
        "usually kept parallel structure in colon lists of facts",
    ],
    70: [
        "independently built tension through obstacles on the journey",
        "independently chose precise verbs and describing words",
        "independently used a colon after a count sentence to start a list",
        "independently grouped facts under clear subheadings",
        "independently replaced informal words with topic vocabulary",
        "independently used a colon after a complete point to list facts",
    ],
    65: [
        "needed reminders to build tension through obstacles on the journey",
        "needed reminders to choose precise verbs and describing words",
        "needed reminders to use a colon after a count sentence to start a list",
        "needed reminders to group facts under clear subheadings",
        "needed reminders to replace informal words with topic vocabulary",
        "needed reminders to use a colon after a complete point to list facts",
    ],
    60: [
        "independently moved the hero towards the challenge in sequence",
        "independently used adventure words from a word bank",
        "independently wrote a list with commas after a short hint sentence",
        "independently used a title and subheadings",
        "independently used topic words from a word bank",
        "independently joined facts with and, but and because",
    ],
    55: [
        "began to move the hero towards the challenge in sequence",
        "began to use adventure words from a word bank",
        "began to write a list with commas after a short hint sentence",
        "began to use a title and subheadings",
        "began to use topic words from a word bank",
        "began to join facts with and, but and because",
    ],
    40: [
        "worked with an adult to move the hero towards the challenge in sequence",
        "worked with an adult to use adventure words from a word bank",
        "worked with an adult to write a list with commas after a short hint sentence",
        "worked with an adult to use a title and subheadings",
        "worked with an adult to use topic words from a word bank",
        "worked with an adult to join facts with and, but and because",
    ],
}

reading_target_bank = {
    100: [
        "apply retrieval skills to longer, unseen stories",
        "compare how different writers build tension",
        "compare how writers use imagery for effect",
        "apply retrieval skills to unfamiliar historical texts",
        "compare viewpoints across different accounts",
        "compare how formal and informal language affect tone",
    ],
    90: [
        "draw evidence from across a whole story",
        "weigh up alternative interpretations of characters",
        "explore the connotations of single words and images",
        "draw facts together from across a demanding account",
        "evaluate how reliable and balanced an account is",
        "explain how formal vocabulary creates the writer's voice",
    ],
    85: [
        "consistently answer multi-part questions with precise quotations",
        "consistently analyse how the writer builds tension, with evidence",
        "consistently analyse the effect of similes and personification",
        "consistently retrieve precise facts from older, formal language",
        "consistently explain how the writer shapes our view of a person",
        "consistently explain comparisons and formal phrases precisely",
    ],
    80: [
        "answer multi-part questions with precise quotations",
        "analyse how the writer builds tension, with evidence",
        "analyse the effect of similes and personification",
        "retrieve precise facts from older, formal language",
        "explain how the writer shapes our view of a person",
        "explain comparisons and formal phrases precisely",
    ],
    75: [
        "consistently retrieve explicit details using exact quotations",
        "consistently explain what evidence shows about characters",
        "consistently explain phrases in {poss} own words",
        "consistently answer factual questions quoting exact words",
        "consistently make a point about a person and link it to evidence",
        "consistently explain formal phrases in {poss} own words",
    ],
    70: [
        "retrieve explicit details using exact quotations",
        "explain what evidence shows about characters",
        "explain phrases in {poss} own words",
        "answer factual questions quoting exact words",
        "make a point about a person and link it to evidence",
        "explain formal phrases in {poss} own words",
    ],
    65: [
        "independently locate the right paragraph and retrieve details",
        "independently infer feelings from what characters say and do",
        "independently work out word meanings from the sentence around them",
        "independently scan to locate names, places and numbers",
        "independently explain reasons for events using details",
        "independently work out formal words using context and word parts",
    ],
    60: [
        "locate the right paragraph and retrieve details",
        "infer feelings from what characters say and do",
        "work out word meanings from the sentence around them",
        "scan to locate names, places and numbers",
        "explain reasons for events using details",
        "work out formal words using context and word parts",
    ],
    55: [
        "independently find a simple named detail in a short extract",
        "independently identify obvious feelings using a clear clue",
        "independently match new words to meanings with a dictionary",
        "independently find a simple fact in a short paragraph",
        "independently say what the writer thinks using one clear clue",
        "independently match formal words to meanings with a dictionary",
    ],
    40: [
        "begin to find a simple named detail in a short extract",
        "begin to identify obvious feelings using a clear clue",
        "begin to match new words to meanings with a dictionary",
        "begin to find a simple fact in a short paragraph",
        "begin to say what the writer thinks using one clear clue",
        "begin to match formal words to meanings with a dictionary",
    ],
}

writing_target_bank = {
    100: [
        "experiment with structure to delay the climax",
        "choose words for their precise shade of meaning",
        "use structure and punctuation to delay the climax",
        "judge which facts are most useful for the reader",
        "vary technical terms without losing precision",
        "vary sentence structures for clarity and authority",
    ],
    90: [
        "weave every build-up feature together",
        "build seven increasingly disturbing layers of one sense",
        "vary sentences and punctuation to control pace",
        "shape the report for a specific audience",
        "use precise terms to define and classify",
        "combine colons, the passive and the zero conditional with ease",
    ],
    85: [
        "consistently plant clues and stop just before the climax",
        "consistently layer one sense into a vivid chain of images",
        "consistently build colon lists with hyphenated adjectives and a semicolon",
        "consistently keep every fact relevant to its paragraph heading",
        "consistently use technical terms and factual describing words",
        "consistently use the passive and zero conditional accurately",
    ],
    80: [
        "plant clues and stop just before the climax",
        "layer one sense into a vivid chain of images",
        "build colon lists with hyphenated adjectives and a semicolon",
        "keep every fact relevant to its paragraph heading",
        "use technical terms and factual describing words",
        "use the passive and zero conditional accurately",
    ],
    75: [
        "consistently remind the reader of the quest in a brief thought",
        "consistently show feelings through actions and body language",
        "consistently order colon lists from least to most alarming",
        "consistently open with a Define and Classify paragraph",
        "consistently keep an impersonal, formal tone",
        "consistently keep parallel structure in colon lists of facts",
    ],
    70: [
        "remind the reader of the quest in a brief thought",
        "show feelings through actions and body language",
        "order colon lists from least to most alarming",
        "open with a Define and Classify paragraph",
        "keep an impersonal, formal tone",
        "keep parallel structure in colon lists of facts",
    ],
    65: [
        "independently build tension through obstacles on the journey",
        "independently choose precise verbs and describing words",
        "independently use a colon after a count sentence to start a list",
        "independently group facts under clear subheadings",
        "independently replace informal words with topic vocabulary",
        "independently use a colon after a complete point to list facts",
    ],
    60: [
        "build tension through obstacles on the journey",
        "choose precise verbs and describing words",
        "use a colon after a count sentence to start a list",
        "group facts under clear subheadings",
        "replace informal words with topic vocabulary",
        "use a colon after a complete point to list facts",
    ],
    55: [
        "independently move the hero towards the challenge in sequence",
        "independently use adventure words from a word bank",
        "independently write a list with commas after a short hint sentence",
        "independently use a title and subheadings",
        "independently use topic words from a word bank",
        "independently join facts with and, but and because",
    ],
    40: [
        "begin to move the hero towards the challenge in sequence",
        "begin to use adventure words from a word bank",
        "begin to write a list with commas after a short hint sentence",
        "begin to use a title and subheadings",
        "begin to use topic words from a word bank",
        "begin to join facts with and, but and because",
    ],
}

closer_bank = ["A positive term with good progress made.", "Well done on the progress made this term.", "A strong term with much to build on."]

# Optional classwork and homework next steps (click up to two).
habits_bank = {
    "Classwork: completion": "complete every classwork task in full",
    "Classwork: promptness": "start each task as soon as instructions are given",
    "Classwork: quality": "proofread classwork before handing it in",
    "Homework: completion": "complete every part of each homework task",
    "Homework: promptness": "submit every homework task by the deadline",
    "Homework: quality": "check homework carefully before submitting it",
}
