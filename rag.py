"""Step 5-7: retrieve top-k records, build grounded prompt, call the LLM."""
import os
import pickle

import faiss
import requests
from dotenv import load_dotenv
from sentence_transformers import SentenceTransformer

load_dotenv()

INDEX_DIR = "index"
EMBED_MODEL = "all-MiniLM-L6-v2"
NOT_FOUND = "I could not find this information in the provided dataset."

SYSTEM_PROMPT = (
    "You are a college FAQ assistant. Answer using only the retrieved context. "
    f'If the context does not contain the answer, say: "{NOT_FOUND}" '
    "Do not invent facts. Do not use outside knowledge."
)


class RAGBot:
    def __init__(self):
        self.embedder = SentenceTransformer(EMBED_MODEL)
        self.index = faiss.read_index(f"{INDEX_DIR}/faiss.index")
        with open(f"{INDEX_DIR}/records.pkl", "rb") as f:
            data = pickle.load(f)
        self.df, self.docs = data["df"], data["docs"]

    # ---- Retrieval ----
    def retrieve(self, question: str, k: int = 3):
        q = self.embedder.encode([question], normalize_embeddings=True).astype("float32")
        scores, ids = self.index.search(q, k)
        return [
            {"score": float(s), "doc": self.docs[i], "row": self.df.iloc[i].to_dict()}
            for s, i in zip(scores[0], ids[0]) if i != -1
        ]

    # ---- Prompt ----
    @staticmethod
    def build_prompt(question: str, hits: list[dict]) -> str:
        context = "\n\n".join(f"[{n}] {h['doc']}" for n, h in enumerate(hits, 1))
        return f"Context:\n{context}\n\nQuestion: {question}\n\nAnswer:"

    # ---- LLM ----
    @staticmethod
    def call_llm(prompt: str, provider: str | None = None) -> str:
        provider = (provider or os.getenv("LLM_PROVIDER", "groq")).lower()
        messages = [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": prompt},
        ]
        if provider == "groq":
            from groq import Groq
            client = Groq(api_key=os.getenv("GROQ_API_KEY"))
            resp = client.chat.completions.create(
                model=os.getenv("GROQ_MODEL", "llama-3.1-8b-instant"),
                messages=messages,
                temperature=0,
            )
            return resp.choices[0].message.content.strip()
        if provider == "ollama":
            resp = requests.post(
                "http://localhost:11434/api/chat",
                json={
                    "model": os.getenv("OLLAMA_MODEL", "llama3.2"),
                    "messages": messages,
                    "stream": False,
                    "options": {"temperature": 0},
                },
                timeout=120,
            )
            resp.raise_for_status()
            return resp.json()["message"]["content"].strip()
        raise ValueError(f"Unknown provider: {provider}")

    # ---- Full pipeline ----
    def ask(self, question: str, k: int = 3, threshold: float = 0.35, provider: str | None = None):
        hits = self.retrieve(question, k)
        best = hits[0]["score"] if hits else 0.0
        # Guardrail: if nothing is similar enough, refuse WITHOUT calling the LLM
        if best < threshold:
            return {"answer": NOT_FOUND, "sources": hits, "llm_called": False}
        answer = self.call_llm(self.build_prompt(question, hits), provider)
        return {"answer": answer, "sources": hits, "llm_called": True}
