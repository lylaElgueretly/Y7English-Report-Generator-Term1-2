# =========================================================
# comment_engine.py  (version 7)
# One comment in the original structure:
#   attitude, reading, writing, next steps, closer.
#
# sel = {
#   "attitude": 85,
#   "grades": {"fiction.vocab_context": 100, "fiction.inference": 60, ...},
#   "focus": {"reading": None, "writing": "report.grammar"},   # None = weakest
#   "habits": ["hw_promptness"],                               # optional, up to 2
# }
# Reading / writing sentence: the strongest graded criterion of each genre,
# at its own band. Next step: the weakest graded criterion in each area.
# =========================================================
import random

PRONOUNS = {"She / her": ("she", "her"), "He / his": ("he", "his"), "They / their": ("they", "their")}


def fill(t, name, pron):
    p, poss = PRONOUNS[pron]
    return t.format(name=name, p=p, P=p.capitalize(), poss=poss, Poss=poss.capitalize())


def genres(bank, area):
    return list(bank.STATEMENTS[area])


def area_of(bank, genre):
    return next(a for a in bank.STATEMENTS if genre in bank.STATEMENTS[a])


def graded_in(sel, genre):
    return {k: b for k, b in sel["grades"].items() if k.split(".")[0] == genre}


def check(bank, sel):
    probs = []
    if len(sel.get("habits", [])) > bank.MAX_HABITS:
        probs.append(f"Choose at most {bank.MAX_HABITS} classwork or homework next steps.")
    for a in ("reading", "writing"):
        if not any(graded_in(sel, g) for g in genres(bank, a)):
            probs.append(f"Grade at least one {a} criterion.")
    return probs


def statement(bank, key, band):
    g, c = key.split(".")
    return bank.STATEMENTS[area_of(bank, g)][g]["criteria"][c][band]


def build_once(bank, name, pron, sel, frame_key, rng, two_genres=True, short_habits=False):
    frame = bank.STRUCTURE_FRAMES[frame_key]
    att = sel["attitude"]
    ai = rng.randrange(len(bank.attitude_bank[att]))
    opener = rng.choice(bank.opening_phrases)
    out = [f"{opener} {name} {bank.attitude_bank[att][ai]}."]
    sig = [frame_key, opener, ai]
    nexts = []
    for area in ("reading", "writing"):
        praise = []
        for g in genres(bank, area):
            gg = graded_in(sel, g)
            if gg:
                top = max(gg.values())
                k = rng.choice(sorted(x for x, b in gg.items() if b == top))
                praise.append((top, k))
        praise.sort(key=lambda t: -t[0])
        if not two_genres:
            praise = praise[:1]
        preds = [statement(bank, k, b)[0] for b, k in praise]
        lead = rng.choice(bank.area_leads[area])
        out.append(fill(f"{lead} " + preds[0] + "".join(", and {p} also " + x for x in preds[1:]) + ".", name, pron))
        allg = {k: b for g in genres(bank, area) for k, b in graded_in(sel, g).items()}
        focus = sel["focus"].get(area)
        if focus not in allg:
            low = min(allg.values())
            focus = rng.choice(sorted(k for k, b in allg.items() if b == low))
        nexts.append(statement(bank, focus, allg[focus])[1])
        sig += [lead, tuple(k for _, k in praise), focus]

    style = frame["targets"]
    if style == "separate":
        leads = rng.sample(bank.target_leads, 2)
        out += [fill(f"{ld} {x}.", name, pron) for ld, x in zip(leads, nexts)]
        sig += leads
    else:
        ld = rng.choice(bank.target_leads if style == "joined" else bank.bridge_leads)
        j = ", and {p} should also " if style == "joined" else "; {p} should also "
        out.append(fill(f"{ld} {nexts[0]}{j}{nexts[1]}.", name, pron))
        sig.append(ld)

    hs = sel.get("habits", [])
    if hs:
        lvl = bank.habit_level(att)
        if short_habits and len(hs) > 1:
            out.append(fill("In addition, {p} should focus on " + " and ".join(bank.HABITS[h]["short"] for h in hs) + ".", name, pron))
        else:
            body = "; {p} should also ".join(bank.HABITS[h]["needs"][lvl] for h in hs)
            out.append(fill(f"In addition, {{p}} should {body}.", name, pron))
    if frame["closer"]:
        c = rng.choice(bank.closer_bank)
        out.append(c)
        sig.append(c)
    return " ".join(out), tuple(sig)


def generate(bank, name, pron, sel, frame_choice="auto", used=None, rng=None, tries=150):
    """Return dict(text, frame, sig) or None. Never longer than bank.TARGET_CHARS."""
    rng = rng or random.Random()
    used = used or set()
    frames = list(bank.STRUCTURE_FRAMES)
    if frame_choice == "auto":
        uf = {s[0] for s in used}
        fresh = [f for f in frames if f not in uf]
        rng.shuffle(fresh)
        order = fresh + [f for f in frames if f not in fresh]
    else:
        order = [frame_choice]
    for short, two in ((False, True), (False, False), (True, True), (True, False)):
        for fk in order:
            for _ in range(tries):
                text, sig = build_once(bank, name, pron, sel, fk, rng, two, short)
                if sig not in used and len(text) <= bank.TARGET_CHARS:
                    return {"text": text, "frame": fk, "sig": sig}
    return None
