import re
import time
import requests
import numpy as np
import streamlit as st
from google import genai
from google.genai import types
from pathlib import Path

st.set_page_config(page_title="Ask Khoa's 5G & AI Research", page_icon="🤖")
st.title("🤖 Ask Khoa's 5G & AI Research (RAG)")
st.caption("Bilingual (EN/VI) RAG assistant grounded in Khoa's 8 peer-reviewed papers, 12 IT NAVI developer guides, and REST API docs.")

client = genai.Client(api_key=st.secrets["GEMINI_API_KEY"])

@st.cache_resource
def load_and_index_docs():
    chunks = []
    # Read every .md/.mdx inside docs/ directly from disk (skip default Docusaurus tutorials)
    for path in sorted(Path("docs").rglob("*.md*")):
        if "tutorial-" in str(path) or path.name == "intro.mdx":
            continue
        raw = path.read_text(encoding="utf-8", errors="ignore")
        clean = re.sub(r"<.*?>|!\[.*?\]\(.*?\)", "", raw)
        source = f"{path.parent.name}/{path.name}"

        start = 0
        while start < len(clean):
            c = clean[start : start + 3000].strip()  # larger chunks = fewer than 100 total!
            if len(c) > 100:
                chunks.append(f"[Source: {source}]\n{c}")
            start += 2700  # 300-char overlap

    # Embed in batches of 80 so Free-Tier API handles all 12+ guides smoothly
    all_vecs = []
    batch_size = 20  # gentle on the Free Tier!
    for i in range(0, len(chunks), batch_size):
        batch = chunks[i : i + batch_size]
        for attempt in range(3):
            try:
                res = client.models.embed_content(
                    model="gemini-embedding-001",
                    contents=batch,
                )
                all_vecs.extend([e.values for e in res.embeddings])
                break
            except Exception as e:
                if attempt == 2:
                    st.error(f"Embedding failed on batch {i} ({len(chunks)} chunks total): {e}")
                    st.stop()
                time.sleep(5 * (attempt + 1))  # wait and retry if rate-limited
        time.sleep(1.0)

    vecs = np.array(all_vecs, dtype="float32")
    vecs = vecs / np.linalg.norm(vecs, axis=1, keepdims=True)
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
                            #"The Context is written in first person ('I', 'our') by Khoa. "

                            "You can also answer questions about Khoa's 12 Vietnamese IT NAVI developer guides (Azure, SQL, .NET Core, MVC, React Native, AJAX, jQuery, CSS, Android, iOS, SharePoint, Unity) and API guides (gpu-api.md, login-guide.md). Mention the source file name when helpful. "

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