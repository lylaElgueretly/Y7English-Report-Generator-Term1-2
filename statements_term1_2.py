# =========================================================
# statements_term1_2.py
# Year 7 English  |  Term 1.2  |  Comment bank (version 7)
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
#   Each band has its own wording. Achievement follows "In reading, she";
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
                100: ("retrieved the most telling quotations from stories with precision",
                      "select the shortest quotation that proves each point"),
                90: ("retrieved precise details from stories quickly and accurately",
                      "embed short quotations smoothly into answers"),
                85: ("found relevant evidence in stories accurately and quickly",
                      "answer every part of a question using precise evidence"),
                80: ("retrieved key details from stories accurately",
                      "quote exact words rather than retelling the story"),
                75: ("found most key details in stories with growing accuracy",
                      "check that every part of the question has been answered"),
                70: ("found the main facts in a story extract",
                      "underline the question word before searching the extract"),
                65: ("found key story details when directed to the right paragraph",
                      "scan for key words to locate answers more independently"),
                60: ("located simple details in stories with prompting",
                      "use the question's key words to find the right paragraph"),
                55: ("found simple story details with close guidance",
                      "practise finding one detail at a time in short extracts"),
                40: ("found simple story details with adult support",
                      "find one key detail in a short extract with support"),
            },
            "inference": {
                100: ("explored characters' reactions and the writer's intentions with insight",
                      "weigh up more than one interpretation of a character"),
                90: ("inferred characters' feelings and motives perceptively, with evidence",
                      "explain how the writer builds tension across a whole extract"),
                85: ("explained characters' reactions clearly, supported by evidence",
                      "explain what quotations suggest, not only what they show"),
                80: ("made sound inferences about characters and tension",
                      "link each inference to the writer's choice of words"),
                75: ("inferred how characters feel and backed most points with evidence",
                      "use point, evidence and explanation in every answer"),
                70: ("began to read between the lines about characters' feelings",
                      "support every inference with a short quotation"),
                65: ("made simple inferences about characters when prompted",
                      "explain why a character reacts in a particular way"),
                60: ("described how a character feels using one clue",
                      "say how a character feels and point to one clue"),
                55: ("talked about characters' feelings with guidance",
                      "use sentence starters to explain what a clue shows"),
                40: ("discussed how a character might feel with adult support",
                      "talk through a character's feelings before writing"),
            },
            "vocab_context": {
                100: ("analysed similes, personification and sensory language with flair",
                      "analyse how layers of imagery build a mood"),
                90: ("explained how similes and personification bring a setting to life",
                      "explore the connotations of individual words"),
                85: ("explained the effect of descriptive words and similes clearly",
                      "explain how word choices create tension, not only what they mean"),
                80: ("worked out word meanings from context and identified similes",
                      "explain why a writer chose a simile or personification"),
                75: ("explained the meaning of most new words using context",
                      "explain phrases in {poss} own words with confidence"),
                70: ("identified similes and sensory description in stories",
                      "use context clues before reaching for a dictionary"),
                65: ("worked out some word meanings with dictionary support",
                      "decide which sense a description appeals to"),
                60: ("matched new words to their meanings with a dictionary",
                      "use a dictionary to check meanings in context"),
                55: ("learned the meanings of key story words with guidance",
                      "keep a word bank of new story vocabulary"),
                40: ("learned some key story words with adult support",
                      "learn five new story words each week with support"),
            },
        }},
        "nonfiction": {"label": "Non-fiction", "criteria": {
            "retrieval": {
                100: ("retrieved precise facts from demanding non-fiction with ease",
                      "combine facts from different paragraphs to answer fully"),
                90: ("retrieved precise facts from non-fiction quickly and accurately",
                      "select only the facts that answer each question"),
                85: ("found relevant facts in non-fiction accurately",
                      "answer every part of a question with precise facts"),
                80: ("retrieved key facts from non-fiction texts accurately",
                      "quote exact facts rather than summarising the text"),
                75: ("found most key facts in non-fiction with growing accuracy",
                      "reread the question to check what kind of fact is needed"),
                70: ("found the main facts in a non-fiction text",
                      "skim each paragraph to find where the answer is"),
                65: ("found key facts when directed to the right paragraph",
                      "scan for names, numbers and key words to find facts"),
                60: ("located simple facts in non-fiction with prompting",
                      "use the question's key words to find the right paragraph"),
                55: ("found simple facts with close guidance",
                      "practise finding one fact at a time in short paragraphs"),
                40: ("found simple facts in non-fiction with adult support",
                      "find one fact in a short paragraph with support"),
            },
            "inference": {
                100: ("analysed the writer's purpose and attitude with real insight",
                      "evaluate how reliable and balanced an account is"),
                90: ("inferred the writer's attitude and purpose perceptively",
                      "explain how the writer shapes the reader's view of a person"),
                85: ("explained what a writer's choices reveal about people and events",
                      "link the writer's purpose to specific word choices"),
                80: ("made sound inferences about the writer's purpose and views",
                      "make a point about a person, then link it to evidence"),
                75: ("explained reasons and attitudes using most of the evidence",
                      "explain the writer's purpose using evidence"),
                70: ("began to infer the writer's views from the evidence",
                      "explain reasons for events with a short quotation"),
                65: ("made simple inferences about people when prompted",
                      "explain what an action shows about a person"),
                60: ("explained one reason for an event using a clue",
                      "say what the writer thinks and point to one clue"),
                55: ("talked about the writer's feelings with guidance",
                      "use sentence starters to explain what evidence shows"),
                40: ("discussed what the writer thinks with adult support",
                      "talk through the writer's views before writing"),
            },
            "vocab_context": {
                100: ("explained demanding formal vocabulary and its effect precisely",
                      "explain how formal vocabulary shapes the writer's tone"),
                90: ("explained formal vocabulary and comparisons in context precisely",
                      "explain how comparisons help the reader picture events"),
                85: ("explained the meaning of formal phrases in context clearly",
                      "explain phrases in {poss} own words with precision"),
                80: ("worked out unfamiliar formal words from context",
                      "use the surrounding sentence to work out formal words"),
                75: ("explained most formal words using context and a dictionary",
                      "explain a phrase in {poss} own words before quoting it"),
                70: ("understood key formal vocabulary in context",
                      "use context clues before checking a dictionary"),
                65: ("worked out some formal words with dictionary support",
                      "break long words into prefixes, roots and suffixes"),
                60: ("matched formal words to their meanings with a dictionary",
                      "use a dictionary to check meanings in context"),
                55: ("learned key non-fiction words with guidance",
                      "keep a glossary of new non-fiction words"),
                40: ("learned some non-fiction words with adult support",
                      "learn key non-fiction words with picture support"),
            },
        }},
    },
    "writing": {
        "quest": {"label": "Quest build-up", "criteria": {
            "features": {
                100: ("crafted build-ups that remind, foreshadow and stop just short of the climax",
                      "control how slowly the clues reveal the danger"),
                90: ("built tension skilfully, planting clues that hint at the climax",
                      "end the build-up with dialogue and action, before the climax"),
                85: ("reminded the reader of the quest briefly and built tension well",
                      "plant a sensory clue without naming the villain"),
                80: ("included obstacles, rising tension and a hint of the climax",
                      "remind the reader of the quest in two or three sentences of thought"),
                75: ("included most build-up features, including a reminder of the quest",
                      "add an obstacle that makes the journey more dangerous"),
                70: ("moved the hero towards the challenge with some rising tension",
                      "add a clue that makes the reader wonder what is near"),
                65: ("included some build-up features with a model",
                      "remind the reader what the hero is trying to find"),
                60: ("wrote a simple build-up using a planning frame",
                      "include the quest, an obstacle and a clue in each build-up"),
                55: ("planned a build-up with close guidance",
                      "use the build-up planning frame for each paragraph"),
                40: ("planned a short build-up with adult support",
                      "say what the hero is looking for before writing"),
            },
            "vocabulary": {
                100: ("built seven vivid layers of one sense with precise vocabulary",
                      "make each sensory layer more unsettling than the last"),
                90: ("chose precise, vivid vocabulary to layer sensory detail",
                      "choose words for their precise shade of meaning"),
                85: ("used ambitious adventure vocabulary to build atmosphere",
                      "sustain one sense across all seven layers"),
                80: ("used precise verbs and describing words to show feelings",
                      "show feelings through actions and body language, not labels"),
                75: ("used adventure vocabulary and some sensory layers",
                      "replace general verbs with precise ones"),
                70: ("used some adventure vocabulary from the word bank",
                      "build three layers of one sense before adding more"),
                65: ("added describing words before nouns with support",
                      "make describing words grow stronger through a list"),
                60: ("used adventure words from a word bank",
                      "use the adventure vocabulary guide when drafting"),
                55: ("chose simple describing words with guidance",
                      "learn five adventure words each week and use them"),
                40: ("used key adventure words with adult support",
                      "use a personal word bank when writing"),
            },
            "grammar": {
                100: ("used colons, hyphenated adjectives and semicolons to control tension",
                      "vary sentence length deliberately to control pace"),
                90: ("used a count sentence, colon and layered list to build tension",
                      "use possessive phrases to bring the danger closer"),
                85: ("used colon lists with hyphenated adjectives effectively",
                      "use a semicolon to split a long list into two groups"),
                80: ("used a colon to introduce a list of tense details",
                      "order list details from least to most alarming"),
                75: ("punctuated colon lists accurately with commas",
                      "add hyphenated adjectives to the first details in a list"),
                70: ("used a colon and list with some accuracy",
                      "follow a hint sentence with a very short sentence"),
                65: ("used very short sentences to create a pause",
                      "write a count sentence before the colon"),
                60: ("wrote a colon list using a sentence frame",
                      "use a colon only after a complete sentence"),
                55: ("attempted a colon list with close guidance",
                      "use the colon list frame to build tension"),
                40: ("attempted a colon with adult support",
                      "copy and adapt a model colon sentence"),
            },
        }},
        "report": {"label": "Non-chronological report", "criteria": {
            "features": {
                100: ("produced authoritative reports with clearly classified, relevant facts",
                      "adapt the report for a specific audience"),
                90: ("organised reports into well-chosen sections with relevant facts",
                      "end with a paragraph that explains why the topic matters"),
                85: ("wrote clear reports with headings and a defining opening",
                      "leave out facts that do not fit the paragraph heading"),
                80: ("grouped relevant facts under clear headings",
                      "open each section with a clear point"),
                75: ("included most report features and stayed on topic",
                      "add a Define and Classify paragraph at the start"),
                70: ("included a title, headings and some relevant facts",
                      "choose facts that teach the reader something new"),
                65: ("organised facts into sections with a model",
                      "plan one paragraph for each subheading"),
                60: ("used headings with the step by step guide",
                      "use the step by step guide to plan each section"),
                55: ("sorted facts under headings with close guidance",
                      "use a writing frame to plan the report"),
                40: ("sorted facts under headings with adult support",
                      "group facts under headings with support"),
            },
            "vocabulary": {
                100: ("used precise technical and factual vocabulary throughout",
                      "use precise terms to classify and define"),
                90: ("chose accurate, factual describing words consistently",
                      "use words like usually and often to keep facts accurate"),
                85: ("used technical vocabulary in a formal, impersonal tone",
                      "add a factual describing word to each key noun"),
                80: ("kept a mostly formal tone with some technical vocabulary",
                      "replace general words with technical terms"),
                75: ("used factual describing words in most sentences",
                      "keep the tone impersonal throughout"),
                70: ("used some topic vocabulary in a formal style",
                      "avoid personal opinions in report writing"),
                65: ("began to replace informal words with formal ones",
                      "check each sentence for informal words"),
                60: ("used topic words from a word bank",
                      "use the report word bank when drafting"),
                55: ("chose formal words with close guidance",
                      "learn key topic words and their meanings"),
                40: ("chose formal words from a word bank with support",
                      "use a word bank of formal words when writing"),
            },
            "grammar": {
                100: ("used colons, the passive and the zero conditional with control",
                      "vary sentence structures for clarity and authority"),
                90: ("used colon lists with parallel structure and the passive voice",
                      "add signposts such as as a result to link ideas"),
                85: ("used a colon after a complete point to expand ideas",
                      "keep every list item a clause with a subject and verb"),
                80: ("used the passive voice and zero conditional accurately",
                      "leave out the by-phrase when the doer is unimportant"),
                75: ("used colon lists and the passive voice with some accuracy",
                      "use the zero conditional without will"),
                70: ("formed simple passive and zero conditional sentences",
                      "use the Oxford comma before the final list item"),
                65: ("used a colon to introduce a list of facts",
                      "use subject, be and past participle for the passive"),
                60: ("formed passive sentences with a model",
                      "write a complete point before using a colon"),
                55: ("attempted colon lists with close guidance",
                      "use the colon frame to expand one fact"),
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
