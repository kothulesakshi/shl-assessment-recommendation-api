from flask import Flask, request, jsonify
import faiss
import pickle
from sentence_transformers import SentenceTransformer

app = Flask(__name__)

# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Load FAISS index
index = faiss.read_index("assessment.index")

# Load metadata
with open("metadata.pkl", "rb") as f:
    data = pickle.load(f)


# ---------------- HOME API ----------------
@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "SHL Assessment Recommendation API is Running!"
    })


# ---------------- HEALTH API ----------------
@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "ok"
    })


# ---------------- RECOMMEND API ----------------
@app.route("/recommend", methods=["POST"])
def recommend():

    body = request.get_json()

    if not body:
        return jsonify({
            "reply": "Please send JSON data.",
            "recommendations": [],
            "end_of_conversation": False
        }), 400

    query = body.get("query", "").strip()

    if query == "":
        return jsonify({
            "reply": "Please enter a query.",
            "recommendations": [],
            "end_of_conversation": False
        }), 400

    # Create embedding
    embedding = model.encode([query])

    # Search FAISS
    distances, indices = index.search(embedding, 5)

    recommendations = []

    for idx in indices[0]:

        if idx == -1:
            continue

        item = data[idx]

        recommendations.append({
            "name": item.get("Name", ""),
            "url": item.get("URL", ""),
            "test_type": item.get("Test Type", "")
        })

    return jsonify({
        "reply": "Here are the best matching SHL assessments.",
        "recommendations": recommendations,
        "end_of_conversation": False
    })


# ---------------- START SERVER ----------------
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000, debug=True)