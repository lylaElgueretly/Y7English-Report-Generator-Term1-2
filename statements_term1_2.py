# =========================================================
# statements_term1_2.py
# Year 7 English  |  Term 1.2  |  Comment bank (version 8)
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
#   Each band is a different, observable skill from the guides, and the
#   next step at each band is the skill one band higher. Achievement follows "In reading, she";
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
                100: ("combined details from across a story to answer multi-part questions fully",
                      "select the single most telling quotation for each point"),
                90: ("answered every part of a question with precise, well-chosen quotations",
                      "combine details from different paragraphs in one answer"),
                85: ("quoted exact words from the extract rather than retelling events",
                      "check that every part of a two-part question is answered"),
                80: ("retrieved the key details a question asked for, with short quotations",
                      "quote exact words rather than retelling the story"),
                75: ("found the right part of the extract and retrieved most details",
                      "use short quotations to support each detail"),
                70: ("found explicit information in a single paragraph",
                      "find information that is spread across two paragraphs"),
                65: ("located details after underlining the question word",
                      "find the right paragraph without being directed"),
                60: ("found details when directed to the right paragraph",
                      "underline the question word before searching"),
                55: ("found a simple detail in a short extract with guidance",
                      "use key words from the question to search the extract"),
                40: ("answered simple spoken questions about the story with support",
                      "find one named detail in a short extract with support"),
            },
            "inference": {
                100: ("weighed up different interpretations of characters' reactions",
                      "explore how the writer shapes the reader's sympathy"),
                90: ("explained how tension builds across a whole extract, with evidence",
                      "weigh up more than one interpretation of a character"),
                85: ("explained why characters react as they do, linking clues together",
                      "explain how tension builds across a whole extract"),
                80: ("made a point, gave evidence and explained what it shows",
                      "link two clues to explain why a character reacts"),
                75: ("inferred characters' feelings and supported them with a quotation",
                      "explain what a quotation shows, not only what it says"),
                70: ("worked out a character's feelings from what they say and do",
                      "support each inference with a short quotation"),
                65: ("predicted what might happen next using a clue from the text",
                      "explain how a character feels from what they do"),
                60: ("described how a character feels using one obvious clue",
                      "use a clue to predict what happens next"),
                55: ("talked about a character's feelings with guiding questions",
                      "point to one clue that shows a feeling"),
                40: ("matched simple feelings to characters with adult support",
                      "say how a character feels after hearing the extract"),
            },
            "vocab_context": {
                100: ("analysed how layers of imagery and personification build a mood",
                      "explore the connotations of single words in a description"),
                90: ("explained how personification makes a setting seem alive",
                      "analyse how several images combine to build a mood"),
                85: ("explained the effect of similes on the reader",
                      "explain how personification makes a setting seem alive"),
                80: ("identified similes and personification and what they compare",
                      "explain the effect of a simile on the reader"),
                75: ("explained what phrases mean in {poss} own words",
                      "identify similes and personification and explain the comparison"),
                70: ("worked out word meanings from the surrounding sentence",
                      "explain phrases in {poss} own words"),
                65: ("sorted descriptions by the sense they appeal to",
                      "use the surrounding sentence to work out a word"),
                60: ("matched new words to their meanings using a dictionary",
                      "decide which sense a description appeals to"),
                55: ("chose the correct homophone with guidance",
                      "check a word's meaning in a dictionary independently"),
                40: ("learned the meaning of key story words with support",
                      "use pictures or gestures to learn new story words"),
            },
        }},
        "nonfiction": {"label": "Non-fiction", "criteria": {
            "retrieval": {
                100: ("drew facts together from a demanding account to answer fully",
                      "select only the facts that prove each point"),
                90: ("retrieved precise facts from older, formal language confidently",
                      "combine facts from different paragraphs in one answer"),
                85: ("answered every part of a factual question accurately",
                      "retrieve facts from older, formal language confidently"),
                80: ("retrieved the facts a question asked for, quoting exact words",
                      "answer every part of a two-part question"),
                75: ("found the right paragraph and retrieved most facts",
                      "quote exact facts rather than summarising"),
                70: ("found explicit facts in a single paragraph",
                      "find facts spread across two paragraphs"),
                65: ("found names, places and numbers by scanning",
                      "skim each paragraph to see where an answer is"),
                60: ("found facts when directed to the right paragraph",
                      "scan for names, places and numbers"),
                55: ("found a simple fact in a short paragraph with guidance",
                      "use the question's key words to search"),
                40: ("pointed to a simple fact with adult support",
                      "find one named fact in a short paragraph"),
            },
            "inference": {
                100: ("evaluated how the writer shapes the reader's view of people and events",
                      "judge how reliable and balanced an account is"),
                90: ("explained the writer's purpose and attitude with well-chosen evidence",
                      "explain how the writer shapes the reader's view of a person"),
                85: ("explained what a person's actions reveal about their character",
                      "explain the writer's purpose using precise evidence"),
                80: ("made a point about a person and linked it to evidence",
                      "explain what actions reveal about character"),
                75: ("explained reasons for events using details from the text",
                      "make a point about a person, then link it to evidence"),
                70: ("inferred the writer's feelings from positive and negative words",
                      "explain the reason for an event using details"),
                65: ("explained a reason for an event that the text states",
                      "notice positive and negative words about a person"),
                60: ("said what the writer thinks using one clear clue",
                      "explain why something happened using the text"),
                55: ("talked about the writer's feelings with guiding questions",
                      "point to one word that shows the writer's view"),
                40: ("discussed what happened in the account with adult support",
                      "say what the writer thinks after hearing the text"),
            },
            "vocab_context": {
                100: ("explained how formal vocabulary shapes the writer's tone",
                      "explore how word choices create the writer's voice"),
                90: ("explained comparisons and how they are shaped, in context",
                      "explain how formal vocabulary shapes the writer's tone"),
                85: ("explained demanding phrases in {poss} own words precisely",
                      "explain what a comparison shows and how it is shaped"),
                80: ("worked out formal words from the surrounding sentence",
                      "explain demanding phrases in {poss} own words"),
                75: ("explained most formal words using context and a dictionary",
                      "work out formal words from the surrounding sentence"),
                70: ("matched formal words to their meanings in context",
                      "explain a formal word before checking the dictionary"),
                65: ("broke long words into prefixes, roots and suffixes",
                      "match formal words to their meanings in context"),
                60: ("used a dictionary to find the meaning of formal words",
                      "break long words into prefixes, roots and suffixes"),
                55: ("learned key non-fiction words with guidance",
                      "use a dictionary to check formal words"),
                40: ("matched key words to pictures with adult support",
                      "say what a key word means in simple words"),
            },
        }},
    },
    "writing": {
        "quest": {"label": "Quest build-up", "criteria": {
            "features": {
                100: ("wove every build-up feature together and stopped before the climax",
                      "control how slowly each clue reveals the danger"),
                90: ("planted an incomplete sensory clue and made the hero react to it",
                      "end on dialogue and action that stop before the climax"),
                85: ("reminded the reader of the quest in a brief thought",
                      "plant a sensory clue without naming the villain"),
                80: ("built rising tension through obstacles on the journey",
                      "remind the reader of the quest in two or three sentences of thought"),
                75: ("reminded the reader of the quest, sometimes in more detail than needed",
                      "keep the reminder brief, without retelling the opening"),
                70: ("showed the quest beginning and an obstacle on the journey",
                      "add a clue that makes the reader wonder what is near"),
                65: ("moved the hero towards the challenge in a clear sequence",
                      "add an obstacle that makes the journey harder"),
                60: ("described the journey using the planning frame",
                      "include the quest, an obstacle and a clue"),
                55: ("wrote a short journey paragraph with close guidance",
                      "say what the hero is looking for and why"),
                40: ("told the journey aloud before writing it with support",
                      "write one sentence about where the hero is going"),
            },
            "vocabulary": {
                100: ("built seven increasingly disturbing layers of one sense",
                      "choose words for their precise shade of meaning"),
                90: ("sustained one sense across several vivid layers",
                      "make each sensory layer more unsettling than the last"),
                85: ("showed feelings through actions and body language, not labels",
                      "build layers of one sense into a chain of images"),
                80: ("chose precise verbs that show what is happening",
                      "show feelings through actions and body language"),
                75: ("made describing words grow stronger through a list",
                      "replace general verbs with precise ones"),
                70: ("placed an adjective before each noun to sharpen the detail",
                      "make describing words grow stronger through a list"),
                65: ("used adventure words from the vocabulary guide",
                      "add a describing word before each noun"),
                60: ("used simple adventure words correctly in sentences",
                      "choose adventure words from the vocabulary guide"),
                55: ("chose simple describing words with guidance",
                      "use the word bank when drafting"),
                40: ("used key adventure words with adult support",
                      "learn five adventure words and use one in a sentence"),
            },
            "grammar": {
                100: ("varied sentence length and punctuation deliberately to control pace",
                      "use structure and punctuation to delay the climax"),
                90: ("used a semicolon to split a long list into two groups",
                      "vary sentence length to control pace"),
                85: ("used possessive phrases to bring the danger closer",
                      "use a semicolon to split a long list into two groups"),
                80: ("used hyphenated adjectives to pack detail into a list",
                      "use possessive phrases to bring the danger closer"),
                75: ("ordered list details from least to most alarming",
                      "add hyphenated adjectives to the first details"),
                70: ("introduced a list with a colon after a count sentence",
                      "order list details from least to most alarming"),
                65: ("followed a hint sentence with a very short sentence",
                      "write a count sentence before the colon"),
                60: ("separated list items correctly with commas",
                      "follow a hint sentence with a very short sentence"),
                55: ("wrote a colon list using a sentence frame",
                      "use commas between list items"),
                40: ("copied and adapted a model colon sentence with support",
                      "complete a colon list frame with support"),
            },
        }},
        "report": {"label": "Non-chronological report", "criteria": {
            "features": {
                100: ("adapted the report's content and tone for a specific audience",
                      "judge which facts are most useful for the reader"),
                90: ("ended with a paragraph explaining why the topic matters",
                      "adapt the report for a specific audience"),
                85: ("left out facts that did not fit each paragraph heading",
                      "end with a paragraph explaining why the topic matters"),
                80: ("opened with a Define and Classify paragraph",
                      "choose only facts that fit each paragraph heading"),
                75: ("opened each section with a clear point",
                      "open with a Define and Classify paragraph"),
                70: ("grouped relevant facts under subheadings",
                      "open each section with a clear point"),
                65: ("planned one paragraph for each subheading",
                      "group facts under the right subheading"),
                60: ("used a title and subheadings with the step by step guide",
                      "plan one paragraph for each subheading"),
                55: ("sorted facts into groups with close guidance",
                      "use the step by step guide to plan each section"),
                40: ("said which facts belong together with adult support",
                      "sort facts into two groups before writing"),
            },
            "vocabulary": {
                100: ("used precise terms to define and classify",
                      "vary technical terms without losing precision"),
                90: ("used words like usually and often to keep facts accurate",
                      "use precise terms to define and classify"),
                85: ("added factual describing words to key nouns",
                      "use words like usually and often to keep facts accurate"),
                80: ("used technical vocabulary to explain ideas",
                      "add a factual describing word to key nouns"),
                75: ("kept an impersonal tone without personal opinions",
                      "replace general words with technical terms"),
                70: ("used topic vocabulary in a formal style",
                      "remove personal opinions to keep an impersonal tone"),
                65: ("replaced some informal words with formal ones",
                      "use topic vocabulary in every paragraph"),
                60: ("used topic words from a word bank",
                      "check each sentence for informal words"),
                55: ("chose formal words with close guidance",
                      "use the report word bank when drafting"),
                40: ("chose formal words from a word bank with support",
                      "learn three topic words and their meanings"),
            },
            "grammar": {
                100: ("combined colons, the passive and the zero conditional fluently",
                      "vary sentence structures for clarity and authority"),
                90: ("linked ideas with signposts such as in addition and as a result",
                      "combine colons, the passive and the zero conditional"),
                85: ("kept parallel structure in colon lists",
                      "link ideas with signposts such as as a result"),
                80: ("used the zero conditional to explain facts and routines",
                      "keep every list item a clause with a subject and verb"),
                75: ("used the passive voice, leaving out the doer when unimportant",
                      "use the zero conditional without will"),
                70: ("formed the passive with subject, be and past participle",
                      "leave out the by-phrase when the doer is unimportant"),
                65: ("used an Oxford comma before the final list item",
                      "form the passive with subject, be and past participle"),
                60: ("used a colon after a complete point to introduce facts",
                      "use an Oxford comma before the final list item"),
                55: ("wrote a colon list of facts using a frame",
                      "write a complete point before the colon"),
                40: ("joined two facts in one sentence with support",
                      "join two facts with and or because"),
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
    "cw_completion": {"short": "completing classwork in full", "group": "Classwork", "label": "Completion", "needs": six(
        "keep extending classwork beyond the set task",
        "complete extension tasks as well as core work",
        "complete every classwork task in full",
        "finish classwork within the time given",
        "complete each class task fully with fewer reminders",
        "complete short class tasks with adult support")},
    "cw_promptness": {"short": "starting classwork promptly", "group": "Classwork", "label": "Promptness", "needs": six(
        "continue to start every task promptly and independently",
        "keep starting tasks promptly without prompting",
        "start each task as soon as instructions are given",
        "settle quickly at the start of each task",
        "start tasks promptly with fewer reminders",
        "follow routines to start tasks promptly with support")},
    "cw_quality": {"short": "the quality of classwork", "group": "Classwork", "label": "Quality", "needs": six(
        "keep refining classwork to an exceptional standard",
        "check classwork carefully to refine its precision",
        "proofread classwork before handing it in",
        "present classwork neatly and check it for errors",
        "take more care with the presentation of classwork",
        "complete classwork carefully with adult support")},
    "hw_completion": {"short": "completing homework in full", "group": "Homework", "label": "Completion", "needs": six(
        "keep using homework to extend learning beyond the brief",
        "complete every homework task in full depth",
        "complete every part of each homework task",
        "complete all homework tasks in full",
        "complete each homework task fully",
        "complete homework tasks with home support")},
    "hw_promptness": {"short": "submitting homework on time", "group": "Homework", "label": "Promptness", "needs": six(
        "continue to submit homework promptly and independently",
        "keep submitting homework promptly",
        "submit every homework task by the deadline",
        "plan time to finish homework before the deadline",
        "record homework in a planner and submit it on time",
        "use a planner to remember each homework deadline")},
    "hw_quality": {"short": "the quality of homework", "group": "Homework", "label": "Quality", "needs": six(
        "keep producing homework of an exceptional standard",
        "add extra depth to homework responses",
        "check homework carefully before submitting it",
        "give homework the same care as classwork",
        "take more care with the quality of homework",
        "complete homework carefully with home support")},
}
