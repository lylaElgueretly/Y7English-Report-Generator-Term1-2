# statements_term1_2.py
# Year 7 English | Term 1.2
# This file contains ONLY text banks (no logic), in the same format as
# the original end of year statements.py.
#
# Each band holds a list of variants; the app picks one at random and
# "Another version" picks a different combination.
# Bands run from 100 (exceeding expectations, beyond level) to 40.
#
# Term 1.2 content:
#   Reading: retrieval, inference and vocabulary in context in
#            adventure stories and
#            non-chronological reports.
#   Writing: quest build-up (reminding the reader of the quest, colons
#            for tension, the senses to hint at the climax), show not
#            tell, non-chronological reports (features, colons to expand
#            ideas, passive voice, zero conditional, connecting ideas),
#            topic vocabulary.
#
# Grammar: attitude statements follow the name; reading and writing
# statements follow "In reading, she" / "In writing, she"; target
# statements follow "she should". {poss} = his / her / their.
# Every statement is written to keep the full comment within 499
# characters.

BANDS = [100, 95, 90, 85, 80, 75, 70, 65, 60, 55, 40]

opening_phrases = [
    "This term,",
    "In Term 1.2,",
    "In English this term,",
]

attitude_bank = {
    100: ["worked well beyond the expected level with curiosity and independence",
          "showed exceptional drive, often extending tasks beyond the brief"],
    95:  ["showed outstanding independence and a real love of learning",
          "brought exceptional focus and ambition to every lesson"],
    90:  ["brought outstanding enthusiasm and curiosity to every lesson",
          "showed exceptional drive and took real pride in every task"],
    85:  ["showed excellent commitment and rarely needed prompting",
          "worked with real dedication and took pride in every task"],
    80:  ["showed a confident, positive attitude throughout the term",
          "approached learning with assurance and a willingness to try"],
    75:  ["worked reliably and engaged well with tasks",
          "showed consistent effort and contributed willingly"],
    70:  ["showed a good attitude and responded well to guidance",
          "engaged sensibly with tasks and improved when focused"],
    65:  ["grew in confidence with encouragement and made steady progress",
          "responded positively to support and improved over the term"],
    60:  ["engaged well when tasks were clearly structured",
          "worked best with a clear framework and support nearby"],
    55:  ["showed good effort on familiar, structured tasks",
          "did best on structured activities and grew in focus"],
    40:  ["made the most progress with regular adult support",
          "responded well to close guidance and began to focus for longer"],
}

reading_bank = {
    100: ["read stories and reports with insight beyond the expected level",
          "drew perceptive inferences and analysed vocabulary with real flair"],
    95:  ["retrieved and inferred with precision, explaining word choices expertly",
          "read adventure stories and reports with exceptional insight"],
    90:  ["inferred confidently and explained vocabulary in context precisely",
          "retrieved evidence skilfully and drew well-reasoned inferences"],
    85:  ["made strong inferences and explained word choices clearly",
          "retrieved key evidence accurately and inferred meaning confidently"],
    80:  ["retrieved information accurately and made sound inferences",
          "understood stories and reports well, explaining key vocabulary"],
    75:  ["retrieved key details well and began to infer with evidence",
          "understood adventure stories and reports and worked out new words"],
    70:  ["understood the main ideas in stories and reports",
          "retrieved key information and began to read between the lines"],
    65:  ["located key information with some guidance",
          "retrieved details from familiar texts and worked out some new words"],
    60:  ["followed stories and reports well after discussion beforehand",
          "found key details when guided to the right section"],
    55:  ["understood short passages with adult support",
          "located simple details with close guidance"],
    40:  ["accessed stories and reports with adult support",
          "answered simple questions about texts with support"],
}

writing_bank = {
    100: ["wrote gripping build-ups and authoritative reports beyond the expected level",
          "crafted writing with flair, precise vocabulary and controlled colons"],
    95:  ["used colons and the senses masterfully to foreshadow the climax",
          "wrote exceptional reports with precise technical vocabulary"],
    90:  ["built tension skilfully and wrote well-organised, formal reports",
          "used colons and sensory detail with real control"],
    85:  ["reminded the reader of the quest and built tension effectively",
          "wrote clear, formal reports using colons to expand ideas"],
    80:  ["wrote quest build-ups that built tension well",
          "organised reports clearly with a mostly formal tone"],
    75:  ["used colons and sensory detail to build tension",
          "included most report features and linked ideas clearly"],
    70:  ["included the main features of quest build-ups and reports",
          "organised ideas clearly using familiar connectives"],
    65:  ["wrote organised build-ups and reports with support",
          "used some topic vocabulary and report features with guidance"],
    60:  ["wrote short build-ups and reports using a model",
          "used headings and simple connectives with a frame"],
    55:  ["completed writing tasks well with close guidance",
          "began to write more independently with a frame"],
    40:  ["wrote short pieces with considerable adult support",
          "shared ideas in writing with support from a frame"],
}

reading_target_bank = {
    100: ["compare how writers build suspense across texts",
          "weigh up alternative interpretations of a text"],
    95:  ["analyse the connotations of individual words",
          "evaluate how reports present information objectively"],
    90:  ["explore how vocabulary builds tension and mood",
          "explain what quotations suggest in more depth"],
    85:  ["develop inferences by explaining implied meaning",
          "explain the effect of word choices, not just their meaning"],
    80:  ["support every inference with a short quotation",
          "explain how writers' choices affect the reader"],
    75:  ["move from retrieving facts to explaining ideas",
          "use context clues to explain unfamiliar words"],
    70:  ["back up answers with evidence from the text",
          "read between the lines to explain characters' feelings"],
    65:  ["skim headings and key words to find information",
          "use context to work out unfamiliar words"],
    60:  ["reread passages and highlight key details",
          "use the question's key words to find answers"],
    55:  ["read daily to build fluency and confidence",
          "retell what has been read in {poss} own words"],
    40:  ["read short texts with support and find the main idea",
          "build reading stamina with familiar texts"],
}

writing_target_bank = {
    100: ["take creative risks with structure for deliberate effects",
          "layer the senses subtly to foreshadow the climax"],
    95:  ["use the passive voice purposefully to control emphasis",
          "select words for their precise shade of meaning"],
    90:  ["refine word choices so every decision serves the writing",
          "vary sentence length to control pace and tension"],
    85:  ["use colons to expand ideas with precise examples",
          "sustain show not tell across whole paragraphs"],
    80:  ["use the zero conditional to explain causes in reports",
          "remind the reader of the quest as tension rises"],
    75:  ["use more ambitious vocabulary and varied sentences",
          "use colons to pause before revealing a threat"],
    70:  ["keep a formal tone from start to finish in reports",
          "add sensory detail that hints at danger ahead"],
    65:  ["plan each piece using the features checklist",
          "use a wider range of connectives to link ideas"],
    60:  ["use the step by step guide to plan each section",
          "improve drafts by focusing on one feature at a time"],
    55:  ["use writing frames to include key features",
          "learn and use five new topic words each week"],
    40:  ["write in complete, linked sentences with support",
          "rehearse sentences aloud before writing them"],
}

closer_bank = [
    "A positive term with good progress made.",
    "Well done on the progress made this term.",
    "A strong term with much to build on.",
]

# Optional classwork and homework next steps (click up to two).
# Each follows "{P} should also".
habits_bank = {
    "Classwork: completion": "complete every classwork task in full",
    "Classwork: promptness": "start each task as soon as instructions are given",
    "Classwork: quality":    "proofread classwork before handing it in",
    "Homework: completion":  "complete every part of each homework task",
    "Homework: promptness":  "submit every homework task by the deadline",
    "Homework: quality":     "check homework carefully before submitting it",
}
