# RAG-Based College FAQ Chatbot

A Retrieval-Augmented Generation chatbot that answers **only** from a supplied dataset
(`data/faq.csv`). If the answer is not in the dataset it replies:
*"I could not find this information in the provided dataset."*

## Architecture
User Question → Sentence-Transformer embedding → FAISS vector search → top-k records →
LLM prompt with context only → grounded answer → Streamlit UI

## Tech stack
Python · Pandas · Sentence Transformers (`all-MiniLM-L6-v2`) · FAISS · Groq (Llama 3.1) or Ollama · Streamlit

## Setup
```bash
python -m venv venv
venv\Scripts\activate          # Windows   (Mac/Linux: source venv/bin/activate)
pip install -r requirements.txt
copy .env.example .env         # Mac/Linux: cp .env.example .env
```
Edit `.env` and add your free Groq key from https://console.groq.com
(or set `LLM_PROVIDER=ollama` and run `ollama pull llama3.2`).

## Run
```bash
python make_dataset.py     # (optional) regenerates data/faq.csv
python ingest.py           # clean data, embed, build FAISS index
streamlit run app.py       # launch chatbot
python test_questions.py   # run tests, creates test_report.md
```

## Files
| File | Purpose |
|------|---------|
| `data/faq.csv` | Source dataset (fictional college FAQ) |
| `ingest.py` | Load, clean (nulls/duplicates), build documents, embed, FAISS index |
| `rag.py` | Retrieval, grounded prompt, LLM call (Groq/Ollama), similarity-threshold guardrail |
| `app.py` | Streamlit chat UI with sources + similarity scores |
| `test_questions.py` | 13 test questions -> `test_report.md` |

## How hallucination is prevented
1. System prompt: answer only from context, otherwise return the fixed refusal sentence.
2. Only the retrieved top-k records are sent to the LLM.
3. `temperature = 0`.
4. Similarity threshold (default 0.35): if the best match is too weak, the LLM is not called at all.

## Bonus features included
Source rows + similarity scores, conversation history, adjustable top-k/threshold, multiple LLM options (Groq/Ollama).
