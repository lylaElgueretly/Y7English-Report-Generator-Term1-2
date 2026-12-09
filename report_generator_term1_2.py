# =========================================================
# Y7 ENGLISH REPORT COMMENT GENERATOR  |  version 7 (statements from the Term 1.2 guides)
# Comment structure: attitude, reading, writing, next steps, closer.
# Reading: retrieval, inference, vocabulary in context. Writing: features,
# vocabulary, grammar. One tap grades a genre; each criterion can be changed.
# The comment builds live. Strict 499 character limit.
# Term banks: statements_term1_2.py (ready),
#             statements_end_of_year.py (placeholder)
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
SHORT = {b: str(b) for b in term1_2.BANDS}

st.set_page_config(page_title="Y7 English Report Comments", layout="wide")
for k, v in {"report": [], "used": {}, "current": None, "shown": set(), "sel_hash": None,
             "edit_key": 0, "form_id": 0}.items():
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
level_opts = bank.BANDS


def level_tap(key, label="Grade"):
    return st.segmented_control(label, level_opts, format_func=lambda b: SHORT[b],
                                key=key, label_visibility="collapsed")


def set_genre(genre):
    band = ss.get(f"g_{genre}_{fid}")
    if band is None:
        return
    area = eng.area_of(bank, genre)
    for el in bank.CRITERIA[area]:
        ss[f"sk_{genre}.{el}_{fid}"] = band
    ss[f"g_{genre}_{fid}"] = None


left, right = st.columns([3, 2], gap="large")

with left:
    st.header("1  General attitude to learning")
    c1, c2 = st.columns([3, 2])
    name = c1.text_input("Student name", key=f"name_{fid}", placeholder="Student name",
                         label_visibility="collapsed").strip()
    pron = c2.segmented_control("Pronouns", list(eng.PRONOUNS), default="She / her",
                                format_func=lambda p: p.split(" / ")[0], key=f"pron_{fid}",
                                label_visibility="collapsed") or "She / her"
    a1, a2 = st.columns([1, 4])
    a1.markdown("**Attitude**")
    with a2:
        att = level_tap(f"att_{fid}")

    st.header("2  Achieved in reading and writing")
    st.caption("Tap a band on a genre to grade its three criteria at once, then change any criterion "
               "that differs. Tap a band again to clear it. 100 = beyond expectations.")
    grades, focus = {}, {}
    for area in ("reading", "writing"):
        with st.container(border=True):
            st.subheader(f"{bank.AREAS[area]['label']}  ·  " + ", ".join(bank.CRITERIA[area].values()))
            for genre, gdef in bank.STATEMENTS[area].items():
                g1, g2 = st.columns([2, 3])
                g1.markdown(f"**{gdef['label']}**")
                with g2:
                    st.segmented_control("All", level_opts, format_func=lambda b: "All " + SHORT[b],
                                         key=f"g_{genre}_{fid}", on_change=set_genre, args=(genre,),
                                         label_visibility="collapsed")
                for el, el_label in bank.CRITERIA[area].items():
                    k = f"{genre}.{el}"
                    r1, r2 = st.columns([2, 3])
                    r1.write(" " + el_label)
                    with r2:
                        g = level_tap(f"sk_{k}_{fid}", el_label)
                    if g is not None:
                        grades[k] = g
    st.header("3  Next steps")
    st.caption("Reading and writing: Auto uses the lowest grade, or choose the criterion to target. "
               "Classwork and homework are optional (up to 2) and use the attitude level.")
    with st.container(border=True):
        for area in ("reading", "writing"):
            options = [None] + [k for k in grades if eng.area_of(bank, k.split(".")[0]) == area]
            label_of = lambda k, a=area: (bank.STATEMENTS[a][k.split(".")[0]]["label"] + ": "
                                          + bank.CRITERIA[a][k.split(".")[1]])
            focus[area] = st.segmented_control(bank.AREAS[area]["label"], options, default=None,
                                               format_func=lambda k, f=label_of: "Auto" if k is None else f(k),
                                               key=f"focus_{area}_{fid}")
        habits = st.segmented_control("Classwork and homework (optional, up to 2)", list(bank.HABITS),
                                      selection_mode="multi",
                                      format_func=lambda k: f"{bank.HABITS[k]['group']}: {bank.HABITS[k]['label']}",
                                      key=f"habits_{fid}") or []

sel = {"attitude": att, "grades": grades, "focus": focus, "habits": list(habits)}

with right:
    st.subheader("Comment")
    frame_choice = st.segmented_control("Structure", ["auto"] + list(bank.STRUCTURE_FRAMES), default="auto",
                                        format_func=lambda f: "Auto" if f == "auto" else f"Structure {f}",
                                        key="frame") or "auto"
    missing = [] if name else ["name"]
    if att is None:
        missing.append("attitude")
    probs = eng.check(bank, sel)
    missing += [p.replace("Grade at least one ", "a ").replace(" criterion.", " grade")
                for p in probs if p.startswith("Grade")]
    habit_problem = [p for p in probs if not p.startswith("Grade")]
    used_here = ss.used.get(att, set()) if att else set()

    def make(fresh):
        if fresh:
            ss.shown = set()
        r = eng.generate(bank, name, pron, sel, frame_choice, used_here | ss.shown, random.Random())
        ss.current = r
        if r:
            ss.shown.add(r["sig"])
        ss.edit_key += 1

    if habit_problem:
        st.error(habit_problem[0])
        ss.current, ss.sel_hash = None, None
    elif missing:
        st.info("Still needed: " + ", ".join(missing) + ".")
        ss.current, ss.sel_hash = None, None
    else:
        h = json.dumps([name, pron, sel, frame_choice], sort_keys=True, default=str)
        if h != ss.sel_hash:          # live: rebuild whenever a tap changes the inputs
            ss.sel_hash = h
            make(True)
        if used_here:
            st.warning(f"{len(used_here)} pupil(s) already at this attitude level. "
                       "This comment avoids their wording and structure.")
        if ss.current is None:
            st.error("No new version left for these choices. Change a grade or the structure.")
        else:
            cur = ss.current
            text = st.text_area("Comment (editable, 499 characters maximum)", value=cur["text"], height=250,
                                max_chars=bank.TARGET_CHARS, key=f"edit_{ss.edit_key}")
            st.caption(f"{len(text)} / {bank.TARGET_CHARS} characters  ·  structure {cur['frame']}")
            b1, b2 = st.columns(2)
            b1.button("Another version", on_click=make, args=(False,))

            def add(name, att, cur, text):
                ss.report.append({"name": name, "band": att, "frame": cur["frame"], "text": text})
                ss.used.setdefault(att, set()).add(cur["sig"])
                ss.current, ss.shown, ss.sel_hash = None, set(), None
                ss.form_id += 1

            b2.button("Add and next pupil", type="primary", on_click=add, args=(name, att, cur, text))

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
