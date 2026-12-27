import re
import requests
import numpy as np
import streamlit as st
from google import genai
from google.genai import types

st.set_page_config(page_title="Ask Khoa's 5G & AI Research", page_icon="🤖")
st.title("🤖 Ask Khoa's 5G & AI Research (RAG)")
st.caption("Bilingual (EN/VI) RAG assistant grounded strictly in Dinh Nguyen Dang Khoa's 8 peer-reviewed papers.")

client = genai.Client(api_key=st.secrets["GEMINI_API_KEY"])

@st.cache_resource
def load_and_index_docs():
    url = "https://raw.githubusercontent.com/Khoadinh1629/my-docs/main/docs/main_research_summary/Research_summary_1.md"
    r = requests.get(url, timeout=15)
    r.raise_for_status()
    clean = re.sub(r"<.*?>|!\[.*?\]\(.*?\)", "", r.text)

    chunks, start = [], 0
    while start < len(clean):
        c = clean[start : start + 700].strip()
        if len(c) > 80:
            chunks.append(c)
        start += 580  # 120-char overlap

    res = client.models.embed_content(model="gemini-embedding-001", contents=chunks)
    vecs = np.array([e.values for e in res.embeddings], dtype="float32")
    vecs = vecs / np.linalg.norm(vecs, axis=1, keepdims=True)  # L2 normalize for cosine similarity
    return chunks, vecs

chunks, chunk_vecs = load_and_index_docs()

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if prompt := st.chat_input("Ask in English or Vietnamese (e.g., What algorithm detects GPS outliers?)"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Searching Khoa's papers & thinking..."):
            try:
                q_res = client.models.embed_content(model="gemini-embedding-001", contents=prompt)
                q_vec = np.array(q_res.embeddings[0].values, dtype="float32")
                q_vec = q_vec / np.linalg.norm(q_vec)

                scores = chunk_vecs @ q_vec
                top_idx = np.argsort(scores)[-8:][::-1]
                context = "\n\n---\n\n".join([chunks[i] for i in top_idx])

                ans = client.models.generate_content(
                    model="gemini-3.5-flash-lite",  # super fast & Free Tier!
                    contents=f"Context:\n{context}\n\nQuestion: {prompt}",
                    config=types.GenerateContentConfig(
                        system_instruction=(
                            "You are the research assistant for Dinh Nguyen Dang Khoa (M.Eng. in Electronic Engineering, HCMUTE; "
                            "Technical Author & AI/5G Researcher collaborating with VSB-TUO Czech Republic; former QA at TMA Solutions "
                            "and Technical Content Writer at IT NAVI; author of 8 peer-reviewed international papers in PLOS One, MDPI, IEEE, and Springer). "
                            "The Context is written in first person ('I', 'our') by Khoa. "
                            "ONLY reply with a brief greeting if the user's message is purely a greeting (e.g., 'hi', 'hello') with NO question. "
                            "If the user asks about Khoa or his work, always answer concisely using the profile above and the Context. "
                            "STRICTLY reply in English if the Question is in English, and in Vietnamese if the Question is in Vietnamese. "
                            "If the answer is not in the profile or Context, say you don't know."
                        ),
                        temperature=0.1,
                        thinking_config=types.ThinkingConfig(thinking_level="LOW"),
                    ),
                )
                reply = ans.text or f"(Empty response — finish_reason: {ans.candidates[0].finish_reason if ans.candidates else 'none'})"
            except Exception as e:
                reply = f"Error: {e}"

        st.markdown(reply)
        st.session_state.messages.append({"role": "assistant", "content": reply})