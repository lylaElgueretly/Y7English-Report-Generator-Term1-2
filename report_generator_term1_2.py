# =========================================================
# Y7 ENGLISH REPORT COMMENT GENERATOR  |  version 10
# 1 General attitude  2 Achieved  3 Next steps  4 Overall effort
# One band each for reading and writing, with a genre choice. The teacher
# taps the grade of each strength and next step skill. Statements come from
# descending skill ladders (statements_term1_2.py). Strict 499 characters.
# =========================================================
import io
import json
import random

import streamlit as st
from docx import Document

import comment_engine as eng
import statements_term1_2 as term1_2
import statements_end_of_year as end_of_year

TERMS = {"Term 1.2": term1_2, "End of Year": end_of_year}

st.set_page_config(page_title="Y7 English Report Comments", layout="wide")
for k, v in {"report": [], "used": {}, "current": None, "shown": set(), "sel_hash": None,
             "edit_key": 0, "form_id": 0, "version": 0}.items():
    if k not in st.session_state:
        st.session_state[k] = v
ss = st.session_state

st.title("Y7 English Report Comments")
term_label = st.radio("Reporting period", list(TERMS), horizontal=True, label_visibility="collapsed")
bank = TERMS[term_label]
if not getattr(bank, "READY", True):
    st.info("End of Year comments: placeholder. This bank will cover the whole year with the same layout.")
    st.stop()

fid = ss.form_id


def band_tap(key, label):
    return st.segmented_control(label, bank.BANDS, key=key, label_visibility="collapsed",
                                format_func=lambda b: str(b))


def skill_rows(area, kind):
    """kind = 'strengths' or 'next'. Returns {skill: band}."""
    chosen = {}
    for k, label in bank.SKILL_LABELS[area].items():
        hint = bank.SKILL_HINTS.get(area, {}).get(k)
        c1, c2 = st.columns([2, 5])
        c1.markdown(f"{label}" + (f"  \n<small>{hint}</small>" if hint else ""), unsafe_allow_html=True)
        with c2:
            b = band_tap(f"{kind}_{area}_{k}_{fid}", label)
        if b is not None:
            chosen[k] = b
    return chosen


left, right = st.columns([3, 2], gap="large")
with left:
    st.header("1  General attitude to learning")
    c1, c2 = st.columns([3, 2])
    name = c1.text_input("Student name", key=f"name_{fid}").strip()
    pron = c2.segmented_control("Pronouns", list(eng.PRONOUNS), default="She / her",
                                format_func=lambda p: p.split(" / ")[0], key=f"pron_{fid}") or "She / her"
    a1, a2 = st.columns([2, 5])
    a1.markdown("**Attitude band**")
    with a2:
        att = band_tap(f"att_{fid}", "Attitude band")

    st.header("2  Achieved")
    st.caption("Tap the grade on up to 2 skills per area to name them as strengths. The area band is optional: "
               "if left blank it is worked out from the skills you graded. 100 = beyond expectations.")
    areas = {}
    for area in ("reading", "writing"):
        with st.container(border=True):
            b1, b2 = st.columns([2, 5])
            b1.subheader(area.capitalize())
            with b2:
                band = band_tap(f"band_{area}_{fid}", f"{area} band")
            genre = st.segmented_control("Genre", list(bank.GENRE_OPTIONS[area]), default="both",
                                         format_func=lambda g, a=area: bank.GENRE_OPTIONS[a][g],
                                         key=f"genre_{area}_{fid}") or "both"
            strengths = skill_rows(area, "strengths")
        areas[area] = {"band": band, "genre": genre, "strengths": strengths}

    st.header("3  Next steps (working towards)")
    st.caption("Tap the pupil's current grade in one skill per area. The next step is written one band higher, "
               "using the same wording as Achieved. If one genre is stronger, it targets the other genre. "
               "Only the next steps you tap are written.")
    for area in ("reading", "writing"):
        with st.container(border=True):
            st.markdown(f"**{area.capitalize()}**")
            areas[area]["next"] = skill_rows(area, "next")
    habit = st.segmented_control("Classwork or homework (optional, 1)", list(bank.HABITS),
                                 format_func=lambda k: f"{bank.HABITS[k]['group']}: {bank.HABITS[k]['label']}",
                                 key=f"habit_{fid}")

    st.header("4  Overall effort")
    effort = st.segmented_control("Overall effort", list(bank.EFFORT), format_func=lambda k: bank.EFFORT[k]["label"],
                                  key=f"effort_{fid}", label_visibility="collapsed")

sel = {"attitude": att, "reading": areas["reading"], "writing": areas["writing"],
       "habits": [habit] if habit else [], "effort": effort}

with right:
    st.subheader("Comment")
    frame_choice = st.segmented_control("Structure", ["auto"] + list(bank.STRUCTURE_FRAMES), default="auto",
                                        format_func=lambda f: "Auto" if f == "auto" else f"Structure {f}",
                                        key="frame") or "auto"
    missing = ([] if name else ["name"]) + ([] if att is not None else ["attitude band"]) + \
              [f"a {a} band or a graded {a} skill" for a in ("reading", "writing")
               if eng.effective_band(bank, areas[a]) is None]
    probs = [p for p in eng.check(bank, sel) if not p.startswith("Choose a")] if not missing else []
    used_here = ss.used.get(att, set()) if att is not None else set()

    def make(fresh):
        if fresh:
            ss.shown, ss.version = set(), 0
        else:
            ss.version += 1
        r = eng.generate(bank, name, pron, sel, frame_choice, used_here | ss.shown,
                         eng.seeded_rng(name, frame_choice, ss.version))
        if r is None and not fresh and ss.current is not None:
            ss.version -= 1
            ss.no_more = True              # keep the current comment
            return
        ss.no_more = False
        ss.current = r
        if r:
            ss.shown.add(r["sig"])
        ss.edit_key += 1

    if missing:
        st.info("Still needed: " + ", ".join(missing) + ".")
        ss.current, ss.sel_hash = None, None
    elif probs:
        st.error(" ".join(probs))
    else:
        h = json.dumps([name, pron, sel, frame_choice], sort_keys=True, default=str)
        if h != ss.sel_hash:
            ss.sel_hash = h
            make(True)
        if used_here:
            st.warning(f"{len(used_here)} pupil(s) already at this attitude band. "
                       "This comment avoids their wording and structure.")
        if ss.current is None:
            st.error("This doesn't fit in 499 characters. Remove the classwork or homework step, or one strength.")
        else:
            cur = ss.current
            text = st.text_area("Comment (editable, 499 characters maximum)", value=cur["text"], height=250,
                                max_chars=bank.TARGET_CHARS, key=f"edit_{ss.edit_key}")
            st.caption(f"{len(text)} / {bank.TARGET_CHARS} characters  ·  structure {cur['frame']}")
            c1, c2 = st.columns(2)
            c1.button("Another version", on_click=make, args=(False,), use_container_width=True)
            if ss.get("no_more"):
                st.info("No other version fits in 499 characters. This is the only one for these choices.")

            def add(name, att, cur, text):
                ss.report.append({"name": name, "text": text})
                ss.used.setdefault(att, set()).add(cur["sig"])
                ss.current, ss.shown, ss.sel_hash = None, set(), None
                ss.form_id += 1

            c2.button("Add and next pupil", type="primary", on_click=add, args=(name, att, cur, text),
                      use_container_width=True)

    st.subheader(f"Report ({len(ss.report)})")
    for i, r in enumerate(ss.report):
        with st.expander(f"{r['name']}  ·  {len(r['text'])} chars"):
            st.write(r["text"])
            if st.button("Remove", key=f"rm_{i}"):
                ss.report.pop(i)
                st.rerun()
    if ss.report:
        doc = Document()
        doc.add_heading(f"Year 7 English Report Comments: {term_label}", level=1)
        for r in ss.report:
            doc.add_paragraph(f"{r['name']}: {r['text']}")
        buf = io.BytesIO()
        doc.save(buf)
        st.download_button("Download Word", buf.getvalue(),
                           file_name=f"Y7_English_Comments_{term_label.replace(' ', '_').replace('.', '_')}.docx",
                           mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document")
