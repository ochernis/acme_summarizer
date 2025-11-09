import streamlit as st
from textwrap import dedent
from .text_utils import normalize_dialogue, split_sentences
from .bert_mmr import BERTMMRSummarizer

st.set_page_config(page_title="Acme Recap Card (Prototype)", layout="centered")

st.title("Acme Communications — AI Recap (Prototype)")
st.caption("BERT-based extractive summary • MVP demo")

default_chat = dedent("""\
Alice: Hey team, the launch checklist needs updates.
Bob: I pushed the latest build. QA can start.
Carol: Let's meet at 3pm to review blockers.
Bob: I still need API keys from DevOps.
Alice: I'll ping DevOps now. If blocked, we slip to Monday.
""")

text = st.text_area("Paste a chat/thread:", value=default_chat, height=220)
col1, col2, col3 = st.columns(3)
with col1:
    max_sent = st.slider("Max sentences", 1, 8, 3)
with col2:
    lambda_mmr = st.slider("Diversity (MMR λ)", 0.0, 1.0, 0.65, 0.05)
with col3:
    model_name = st.text_input("Model", "sentence-transformers/bert-base-nli-mean-tokens")

if st.button("Generate Recap"):
    text_norm = normalize_dialogue(text)
    sents = split_sentences(text_norm)
    model = BERTMMRSummarizer(model_name=model_name)
    chosen = model.summarize(sents, max_sentences=max_sent, lambda_mmr=lambda_mmr)

    st.subheader("Recap Card")
    st.markdown("---")
    for _, s in chosen:
        st.markdown(f"- {s}")
    st.markdown("---")
    st.caption("Future work: interactive sections (Decisions / Questions / Action Items).")
