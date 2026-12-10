# =========================================================
# comment_engine.py  (version 10)
# One comment: attitude, reading, writing, next steps, overall effort.
# Every skill and next step named is one the teacher tapped. Wording is
# repeatable: the same pupil and choices give the same comment, and only
# 'Another version' changes it (see seeded_rng).
#
# sel = {
#   "attitude": 85,
#   "reading": {"band": 80, "genre": "fiction",                # both / fiction / nonfiction
#               "strengths": {"inference": 90}, "next": {"retrieval": 70}},
#   "writing": {"band": 75, "genre": "buildup",                # both / buildup / report
#               "strengths": {"features": 85}, "next": {"grammar": 65}},
#   "habits": ["hw_promptness"],                               # optional, up to MAX_HABITS
#   "effort": "good",                                          # optional, key of EFFORT
# }
# =========================================================
import random

PRONOUNS = {"She / her": ("she", "her"), "He / his": ("he", "his"), "They / their": ("they", "their")}


def fill(t, name, pron):
    p, poss = PRONOUNS[pron]
    return t.format(name=name, Name=name, p=p, P=p.capitalize(), poss=poss, Poss=poss.capitalize())


def ladder_for(bank, area, skill, genre_key):
    if area == "reading":
        return bank.READING[skill]
    variants = bank.WRITING[skill]
    return variants.get(genre_key) or variants["both"]


def nearest_band(bank, value):
    return min(bank.BANDS, key=lambda b: (abs(b - value), -b))


def effective_band(bank, a):
    """The area band; if left blank, worked out from the skills the teacher graded."""
    if a.get("band") is not None:
        return a["band"]
    grades = list(a.get("strengths", {}).values()) + list(a.get("next", {}).values())
    return nearest_band(bank, sum(grades) / len(grades)) if grades else None


def prepare(bank, sel):
    """Fill in blank area bands from graded skills."""
    out = dict(sel)
    for area in ("reading", "writing"):
        out[area] = dict(sel[area], band=effective_band(bank, sel[area]))
    return out


def check(bank, sel):
    probs = []
    for area in ("reading", "writing"):
        a = sel[area]
        if effective_band(bank, a) is None:
            probs.append(f"Choose a {area} band or grade a {area} skill.")
        if len(a.get("strengths", {})) > bank.MAX_STRENGTHS_PER_AREA:
            probs.append(f"Tick at most {bank.MAX_STRENGTHS_PER_AREA} {area} strengths.")
        if len(a.get("next", {})) > bank.MAX_NEXT_PER_AREA:
            probs.append(f"Tick at most {bank.MAX_NEXT_PER_AREA} {area} next step.")
    if len(sel.get("habits", [])) > bank.MAX_HABITS:
        probs.append(f"Choose at most {bank.MAX_HABITS} classwork or homework next steps.")
    return probs


def strengths_sentence(bank, sel, area, max_s, rng):
    a = sel[area]
    genre = a.get("genre") or "both"
    st = sorted(a.get("strengths", {}).items(), key=lambda kv: -kv[1])[:max_s]
    if st:
        preds = [ladder_for(bank, area, k, genre)[b][0] for k, b in st]
    else:
        preds = [ladder_for(bank, area, "general", "both")[a["band"]][0]]
    lead = rng.choice(bank.area_leads[area])
    body = preds[0] + "".join(", and {p} also " + x for x in preds[1:])
    return f"{lead} {body}, {bank.GENRE_CLAUSE[area][genre]}.", (lead, tuple(k for k, _ in st))


def next_pred(bank, sel, area):
    a = sel[area]
    genre = a.get("genre") or "both"
    nx = list(a.get("next", {}).items())
    if not nx:
        return None                      # no next step tapped: none written
    skill, band = nx[0]
    if area == "writing" and skill in ("features", "grammar", "vocabulary"):
        target_genre = bank.WEAKER_GENRE.get(genre, "both")
        return ladder_for(bank, area, skill, target_genre)[band][1]   # genre named in the statement
    pred = ladder_for(bank, area, skill, "both")[band][1]
    clause = bank.WEAKER_CLAUSE[area].get(genre)
    return pred + (" " + clause if clause else "")


def build_once(bank, name, pron, sel, frame_key, rng, max_s, short_habits):
    frame = bank.STRUCTURE_FRAMES[frame_key]
    att = sel["attitude"]
    ai = rng.randrange(len(bank.attitude_bank[att]))
    opener = rng.choice(bank.opening_phrases)
    out = [f"{opener} {name} {bank.attitude_bank[att][ai]}."]
    sig = [frame_key, opener, ai]
    for area in ("reading", "writing"):
        s, part = strengths_sentence(bank, sel, area, max_s, rng)
        out.append(s)
        sig.append(part)
    nexts = [x for x in (next_pred(bank, sel, "reading"), next_pred(bank, sel, "writing")) if x]
    hs = sel.get("habits", [])
    habit = None
    if hs:
        lvl = bank.habit_level(att)
        habit = (" and ".join(bank.HABITS[h]["short"] for h in hs) if short_habits
                 else "; {p} should also ".join(bank.HABITS[h]["needs"][lvl] for h in hs))
    if len(nexts) == 1:
        ld = rng.choice(bank.target_leads)
        out.append(f"{ld} {nexts[0]}.")
        sig.append(ld)
    elif len(nexts) == 2:
        if frame["targets"] == "separate":
            leads = rng.sample(bank.target_leads, 2)
            out += [f"{ld} {x}." for ld, x in zip(leads, nexts)]
            sig += leads
        else:
            ld = rng.choice(bank.target_leads if frame["targets"] == "joined" else bank.bridge_leads)
            j = " and " if frame["targets"] == "joined" else "; {p} should also "
            out.append(f"{ld} {nexts[0]}{j}{nexts[1]}.")
            sig.append(ld)
    if habit:
        if nexts:
            tail = (", and focus on " + habit) if short_habits else ("; {p} should also " + habit)
            out[-1] = out[-1][:-1] + tail + "."
        else:
            out.append("Next term, {p} should " + ("focus on " + habit if short_habits else habit) + ".")
    if sel.get("effort"):
        lines = bank.EFFORT[sel["effort"]]["lines"]
        ei = rng.randrange(len(lines))
        out.append(lines[ei])
        sig.append(ei)
    return fill(" ".join(out), name, pron), tuple(sig)


def seeded_rng(name, frame_choice, version):
    """Same pupil + same version = same wording; only 'Another version' changes it."""
    import zlib
    return random.Random(zlib.crc32(f"{name}|{frame_choice}|{version}".encode()))


def generate(bank, name, pron, sel, frame_choice="auto", used=None, rng=None, tries=120):
    """Return dict(text, frame, sig) or None. Never longer than bank.TARGET_CHARS.
    Fallbacks, in order: two strengths per area, then one; full classwork and
    homework wording, then the short form."""
    rng = rng or random.Random()
    used = used or set()
    sel = prepare(bank, sel)
    frames = list(bank.STRUCTURE_FRAMES)
    if frame_choice == "auto":
        uf = {s[0] for s in used}
        fresh = [f for f in frames if f not in uf]
        rng.shuffle(fresh)
        order = fresh + [f for f in frames if f not in fresh]
    else:
        order = [frame_choice]
    for short in (False, True):
        for max_s in range(bank.MAX_STRENGTHS_PER_AREA, 0, -1):
            for fk in order:
                for _ in range(tries):
                    text, sig = build_once(bank, name, pron, sel, fk, rng, max_s, short)
                    if sig not in used and len(text) <= bank.TARGET_CHARS:
                        return {"text": text, "frame": fk, "sig": sig, "named": max_s}
    return None
