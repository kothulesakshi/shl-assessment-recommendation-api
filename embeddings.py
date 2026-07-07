import pandas as pd
import faiss
import pickle
from sentence_transformers import SentenceTransformer

df = pd.read_csv("catalog.csv")

model = SentenceTransformer("all-MiniLM-L6-v2")

texts = (
    df["Name"].fillna("") + " " +
    df["Description"].fillna("") + " " +
    df["Skills"].fillna("")
).tolist()

embeddings = model.encode(texts, show_progress_bar=True)

index = faiss.IndexFlatL2(embeddings.shape[1])
index.add(embeddings)

faiss.write_index(index, "assessment.index")

with open("metadata.pkl", "wb") as f:
    pickle.dump(df.to_dict("records"), f)

print("Embeddings created successfully!")