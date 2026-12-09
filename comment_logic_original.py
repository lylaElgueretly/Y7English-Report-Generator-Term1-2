# comment_logic.py
# Same logic as the original app, with two changes:
#   1. Never cuts text: it picks variants (and drops the closer if
#      needed) so the whole comment is at most 499 characters.
#   2. "Another version" never repeats a combination already shown
#      or already used for another pupil with the same bands.
import itertools
import random

TARGET_CHARS = 499
PRONOUNS = {"Female": ("she", "her"), "Male": ("he", "his"), "They": ("they", "their")}


def lowercase_first(text):
    return text[0].lower() + text[1:] if text else ""


def build(S, name, gender, bands, choice, attitude_target="", habits=()):
    """bands = (att, read, write, read_t, write_t); choice = variant indexes + opener + closer."""
    p, poss = PRONOUNS[gender]
    att, read, write, read_t, write_t = bands
    ai, ri, wi, rti, wti, oi, ci = choice
    f = lambda s: s.replace("{poss}", poss)
    parts = [
        f"{S.opening_phrases[oi]} {name} {S.attitude_bank[att][ai]}."
        + (f" {attitude_target.strip().rstrip('.')}." if attitude_target.strip() else ""),
        f"In reading, {p} {f(S.reading_bank[read][ri])}.",
        f"In writing, {p} {f(S.writing_bank[write][wi])}.",
        f"Next term, {p} should {f(S.reading_target_bank[read_t][rti])}.",
        f"In addition, {p} should {f(S.writing_target_bank[write_t][wti])}.",
    ]
    if habits:
        parts.append(f"{p.capitalize()} should also " + " and ".join(S.habits_bank[h] for h in habits) + ".")
    if ci is not None:
        parts.append(S.closer_bank[ci])
    return " ".join(parts)


def generate(S, name, gender, bands, attitude_target="", habits=(), avoid=(), rng=None):
    """Return (text, choice) or (None, None) if nothing fits."""
    rng = rng or random.Random()
    att, read, write, read_t, write_t = bands
    ranges = [range(len(S.attitude_bank[att])), range(len(S.reading_bank[read])),
              range(len(S.writing_bank[write])), range(len(S.reading_target_bank[read_t])),
              range(len(S.writing_target_bank[write_t])), range(len(S.opening_phrases))]
    combos = list(itertools.product(*ranges))
    rng.shuffle(combos)
    closers = list(range(len(S.closer_bank)))
    for with_closer in (True, False):
        for combo in combos:
            ci = rng.choice(closers) if with_closer else None
            choice = (*combo, ci)
            if choice in avoid:
                continue
            text = build(S, name, gender, bands, choice, attitude_target, habits)
            if len(text) <= TARGET_CHARS:
                return text, choice
    return None, None
