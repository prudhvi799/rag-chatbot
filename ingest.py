"""Step 1-4: load dataset, clean, make documents, embed, build FAISS index."""
import os
import pickle

import faiss
import pandas as pd
from sentence_transformers import SentenceTransformer

DATA_PATH = "data/faq.csv"
INDEX_DIR = "index"
EMBED_MODEL = "all-MiniLM-L6-v2"


def load_and_clean(path: str) -> pd.DataFrame:
    df = pd.read_csv(path)
    print(f"Loaded {len(df)} raw rows")
    df = df.dropna(subset=["question", "answer"])          # remove missing
    df["question"] = df["question"].str.strip()
    df["answer"] = df["answer"].str.strip()
    df = df[(df["question"] != "") & (df["answer"] != "")]
    df = df.drop_duplicates(subset=["question", "answer"]).reset_index(drop=True)
    print(f"{len(df)} rows after cleaning")
    return df


def make_documents(df: pd.DataFrame) -> list[str]:
    """Each row becomes one searchable text chunk."""
    return [
        f"Category: {r.category}\nQuestion: {r.question}\nAnswer: {r.answer}"
        for r in df.itertuples()
    ]


def main():
    df = load_and_clean(DATA_PATH)
    docs = make_documents(df)

    model = SentenceTransformer(EMBED_MODEL)
    embeddings = model.encode(docs, normalize_embeddings=True, show_progress_bar=True)

    # Normalized vectors + inner product = cosine similarity
    index = faiss.IndexFlatIP(embeddings.shape[1])
    index.add(embeddings.astype("float32"))

    os.makedirs(INDEX_DIR, exist_ok=True)
    faiss.write_index(index, f"{INDEX_DIR}/faiss.index")
    with open(f"{INDEX_DIR}/records.pkl", "wb") as f:
        pickle.dump({"df": df, "docs": docs}, f)
    print(f"Index built with {index.ntotal} vectors. Saved to '{INDEX_DIR}/'.")


if __name__ == "__main__":
    main()
