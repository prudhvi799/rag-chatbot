"""Step 8: Streamlit chat UI.  Run: streamlit run app.py"""
import streamlit as st

from rag import RAGBot

st.set_page_config(page_title="College FAQ RAG Chatbot", page_icon="🎓")
st.title("🎓 Sunrise Institute FAQ Chatbot")
st.caption("Answers come only from the supplied dataset (RAG).")


@st.cache_resource
def get_bot():
    return RAGBot()


try:
    bot = get_bot()
except Exception as e:
    st.error(f"Index not found. Run `python ingest.py` first.\n\n{e}")
    st.stop()

with st.sidebar:
    st.header("Settings")
    provider = st.selectbox("LLM provider", ["groq", "ollama"])
    k = st.slider("Top-k records", 1, 6, 3)
    threshold = st.slider("Similarity threshold", 0.0, 0.8, 0.35, 0.05)
    if st.button("Clear chat"):
        st.session_state.messages = []
        st.rerun()

if "messages" not in st.session_state:
    st.session_state.messages = []


def show_sources(sources):
    with st.expander("Sources (retrieved records)"):
        for n, s in enumerate(sources, 1):
            st.markdown(f"**[{n}] similarity: {s['score']:.3f}** · {s['row']['category']}")
            st.write(f"Q: {s['row']['question']}")
            st.write(f"A: {s['row']['answer']}")
            st.divider()


for m in st.session_state.messages:
    with st.chat_message(m["role"]):
        st.write(m["content"])
        if m.get("sources"):
            show_sources(m["sources"])

if q := st.chat_input("Ask about admissions, fees, hostel, placements..."):
    st.session_state.messages.append({"role": "user", "content": q})
    with st.chat_message("user"):
        st.write(q)
    with st.chat_message("assistant"):
        with st.spinner("Searching dataset..."):
            try:
                res = bot.ask(q, k=k, threshold=threshold, provider=provider)
                answer, sources = res["answer"], res["sources"]
            except Exception as e:
                answer, sources = f"Error calling the LLM: {e}", []
        st.write(answer)
        if sources:
            show_sources(sources)
    st.session_state.messages.append({"role": "assistant", "content": answer, "sources": sources})
