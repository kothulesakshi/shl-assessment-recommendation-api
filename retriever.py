import faiss
import pickle
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")

index = faiss.read_index("assessment.index")

with open("metadata.pkl", "rb") as f:
    data = pickle.load(f)


def retrieve(query, top_k=5):
    embedding = model.encode([query])

    distances, indices = index.search(embedding, top_k)

    recommendations = []

    for idx in indices[0]:

        if idx == -1:
            continue

        item = data[idx]

        recommendations.append({
            "name": item["Name"],
            "url": item["URL"],
            "test_type": item["Test Type"]
        })

    return recommendations