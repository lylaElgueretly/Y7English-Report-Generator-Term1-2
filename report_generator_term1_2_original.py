# =========================================
# ENGLISH REPORT COMMENT GENERATOR - Term 1.2
# Same logic as the original app (statements written ahead, one band per
# section). Bands are clickable and the layout is landscape.
# Never longer than 499 characters; "Another version" never repeats.
# =========================================
import io
import random

import streamlit as st
from docx import Document

import comment_logic_original as L
import statements_term1_2_original as S

st.set_page_config(page_title="Y7 English Report Comments, Term 1.2", layout="wide")
st.markdown("<style>div.block-container{padding-top:1.2rem}</style>", unsafe_allow_html=True)

for k, v in {"all_comments": [], "used": {}, "current": None, "shown": set(),
             "inputs": None, "edit_key": 0, "form_id": 0}.items():
    if k not in st.session_state:
        st.session_state[k] = v
ss = st.session_state
fid = ss.form_id

st.title("Y7 English Report Comment Generator · Term 1.2")
tab_term, tab_eoy = st.tabs(["Term 1.2", "End of Year"])
with tab_eoy:
    st.info("End of Year comments: placeholder. A full-year statements file will plug into this same screen.")

with tab_term:
    left, right = st.columns([3, 2], gap="large")

    with left:
        c1, c2 = st.columns([3, 2])
        name = c1.text_input("Student name", key=f"name_{fid}").strip()
        gender = c2.segmented_control("Pronoun", list(L.PRONOUNS), default="Female",
                                      key=f"gender_{fid}") or "Female"

        def band_row(label, key):
            a, b = st.columns([1, 4])
            a.markdown(f"**{label}**")
            with b:
                return st.segmented_control(label, S.BANDS, key=f"{key}_{fid}",
                                            label_visibility="collapsed")

        st.subheader("1  General attitude to learning")
        att = band_row("Attitude", "att")
        attitude_target = st.text_input("Optional attitude next step (typed)", key=f"att_t_{fid}")

        st.subheader("2  Achieved")
        read = band_row("Reading", "read")
        write = band_row("Writing", "write")

        st.subheader("3  Next steps")
        read_t = band_row("Reading target", "read_t")
        write_t = band_row("Writing target", "write_t")
        habits = st.segmented_control("Classwork and homework (optional, up to 2)", list(S.habits_bank),
                                      selection_mode="multi", key=f"habits_{fid}") or []

    with right:
        st.subheader("Comment")
        bands = (att, read, write, read_t, write_t)
        missing = ([] if name else ["name"]) + [lab for lab, b in zip(
            ["attitude", "reading", "writing", "reading target", "writing target"], bands) if b is None]
        if len(habits) > 2:
            st.error("Choose at most 2 classwork or homework next steps.")
        elif missing:
            st.info("Still needed: " + ", ".join(missing) + ".")
            ss.current, ss.inputs = None, None
        else:
            inputs = (name, gender, bands, attitude_target, tuple(habits))
            used_here = ss.used.get(bands, set())

            def make(fresh):
                if fresh:
                    ss.shown = set()
                text, choice = L.generate(S, name, gender, bands, attitude_target, habits,
                                          avoid=used_here | ss.shown, rng=random.Random())
                ss.current = (text, choice) if text else None
                if choice:
                    ss.shown.add(choice)
                ss.edit_key += 1

            if inputs != ss.inputs:            # builds as soon as every band is clicked
                ss.inputs = inputs
                make(True)
            if used_here:
                st.warning(f"{len(used_here)} pupil(s) already added with these bands. "
                           "This comment uses different wording.")
            if ss.current is None:
                st.error("This doesn't fit in 499 characters, or no new wording is left. "
                         "Remove a classwork or homework step or shorten the typed next step.")
            else:
                text = st.text_area("Generated comment (editable)", value=ss.current[0], height=230,
                                    max_chars=L.TARGET_CHARS, key=f"edit_{ss.edit_key}")
                st.caption(f"Character count: {len(text)} / {L.TARGET_CHARS}")
                b1, b2 = st.columns(2)
                b1.button("🔄 Another version", on_click=make, args=(False,), use_container_width=True)

                def add(name, bands, choice, text):
                    ss.all_comments.append(f"{name}: {text}")
                    ss.used.setdefault(bands, set()).add(choice)
                    ss.current, ss.inputs, ss.shown = None, None, set()
                    ss.form_id += 1

                b2.button("✅ Add and next pupil", type="primary", on_click=add,
                          args=(name, bands, ss.current[1], text), use_container_width=True)

        if ss.all_comments:
            st.subheader(f"All comments ({len(ss.all_comments)})")
            for i, c in enumerate(ss.all_comments, 1):
                st.write(f"**{i}.** {c}")
            buf = io.BytesIO()
            doc = Document()
            for c in ss.all_comments:
                doc.add_paragraph(c)
            doc.save(buf)
            st.download_button("📄 Download Full Report (Word)", buf.getvalue(),
                               file_name="English_Report_Comments_Term_1_2.docx",
                               mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document")
