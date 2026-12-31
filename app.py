import html
import re
from pathlib import Path

import pandas as pd
import streamlit as st

BASE = Path(__file__).parent

EXAMPLES = {
    "Positive": "Today I feel so grateful and full of energy. The morning sun was warm and bright, and it instantly lifted my mood. Spending time with friends filled me with joy and comfort.",
    "Negative": "I felt frustrated and anxious all day. The gloomy weather made me sad, and I was disappointed and angry about the problems at work.",
    "Mixed": "There was happiness and excitement, but also harsh words. In the end, acceptance brought calm and peace.",
}


@st.cache_data
def load_dict(filename: str):
    """Entries ending with '*' are prefix roots; others are exact words."""
    roots, full = [], set()
    for line in (BASE / filename).read_text(encoding="utf-8").splitlines():
        w = line.strip().lower()
        if not w:
            continue
        if w.endswith("*"):
            roots.append(w[:-1])
        else:
            full.add(w)
    return tuple(roots), frozenset(full)


def is_match(word, roots, full):
    return word in full or any(word.startswith(r) for r in roots)


def analyze(text):
    pos_roots, pos_full = load_dict("dict_posemo.txt")
    neg_roots, neg_full = load_dict("dict_negemo.txt")
    tokens = re.findall(r"[A-Za-z']+|[^A-Za-z']+", text)
    words, pos, neg, parts = [], [], [], []
    for tok in tokens:
        if not re.match(r"[A-Za-z']", tok):
            parts.append(html.escape(tok))
            continue
        w = tok.lower().strip("'")
        words.append(w)
        esc = html.escape(tok)
        if is_match(w, pos_roots, pos_full):
            pos.append(w)
            parts.append(f'<mark style="background:#b7f0c1">{esc}</mark>')
        elif is_match(w, neg_roots, neg_full):
            neg.append(w)
            parts.append(f'<mark style="background:#f8b4b4">{esc}</mark>')
        else:
            parts.append(esc)
    return words, pos, neg, "".join(parts)


st.set_page_config(page_title="LIWC Nano", page_icon="📘", layout="centered")
st.title("📘 LIWC Nano")
st.caption("Text emotion analyzer: detects positive / negative emotion words and their ratios.")

if "text" not in st.session_state:
    st.session_state.text = EXAMPLES["Mixed"]

cols = st.columns(len(EXAMPLES))
for col, (name, sample) in zip(cols, EXAMPLES.items()):
    if col.button(f"Example: {name}", use_container_width=True):
        st.session_state.text = sample

text = st.text_area("Enter text", key="text", height=160)

if text.strip():
    words, pos, neg, highlighted = analyze(text)
    total = len(words) or 1

    c1, c2, c3 = st.columns(3)
    c1.metric("Total words", len(words))
    c2.metric("Positive", f"{len(pos) / total:.1%}", f"{len(pos)} words")
    c3.metric("Negative", f"{len(neg) / total:.1%}", f"{len(neg)} words", delta_color="inverse")

    st.subheader("Highlighted text")
    st.markdown(highlighted, unsafe_allow_html=True)
    st.caption("🟩 positive   🟥 negative")

    st.subheader("Emotion distribution")
    st.bar_chart(
        pd.DataFrame(
            {"ratio (%)": [len(pos) / total * 100, len(neg) / total * 100]},
            index=["Positive", "Negative"],
        )
    )

    with st.expander("Detected words"):
        st.write("**Positive:**", ", ".join(pos) or "—")
        st.write("**Negative:**", ", ".join(neg) or "—")

    report = (
        f"Total words: {len(words)}\n"
        f"Positive: {len(pos)} ({len(pos) / total:.2%}) {pos}\n"
        f"Negative: {len(neg)} ({len(neg) / total:.2%}) {neg}\n"
    )
    st.download_button("Download result (.txt)", report, file_name="result.txt")
else:
    st.info("Type or paste some text to analyze.")

st.divider()
st.caption("Dictionary-based method inspired by LIWC. Entries ending with * match word prefixes.")
