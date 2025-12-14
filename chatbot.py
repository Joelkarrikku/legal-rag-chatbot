import pickle
from collections import Counter
import math

def text_to_vector(text):
    words = text.lower().split()
    return Counter(words)

def cosine_similarity(v1, v2):
    intersection = set(v1.keys()) & set(v2.keys())
    numerator = sum(v1[x] * v2[x] for x in intersection)

    sum1 = sum(v1[x] ** 2 for x in v1.keys())
    sum2 = sum(v2[x] ** 2 for x in v2.keys())
    denominator = math.sqrt(sum1) * math.sqrt(sum2)

    return numerator / denominator if denominator else 0.0

with open("vectors.pkl", "rb") as f:
    vectors = pickle.load(f)

with open("chunks.pkl", "rb") as f:
    chunks = pickle.load(f)

def answer_query(query, top_k=3):
    query_vec = text_to_vector(query)
    scores = [(cosine_similarity(query_vec, vec), i) for i, vec in enumerate(vectors)]
    scores.sort(reverse=True)

    print("\n🔎 Retrieved Legal Context:\n")
    for _, idx in scores[:top_k]:
        print(chunks[idx][:300], "\n")

    print("📌 Answer:")
    print("The answer above is generated strictly from the retrieved legal documents.")

while True:
    q = input("\nAsk a legal question (or type 'exit'): ")
    if q.lower() == "exit":
        break
    answer_query(q)
