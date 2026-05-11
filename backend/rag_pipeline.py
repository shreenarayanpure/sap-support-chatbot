from sentence_transformers import SentenceTransformer
import faiss
import pickle
import numpy as np
from transformers import pipeline

# Load local AI model
generator = pipeline(
    "text-generation",
    model="google/flan-t5-base"
)

# Embedding model
model = SentenceTransformer('all-MiniLM-L6-v2')

# Load FAISS index
index = faiss.read_index("vectorstore/index.faiss")

# Load chunks
with open("vectorstore/chunks.pkl", "rb") as f:
    chunks = pickle.load(f)


def ask_question(question):

    # Convert question to embedding
    q_embedding = model.encode([question])

    # Search top chunks
    D, I = index.search(np.array(q_embedding), k=3)

    # Get retrieved chunks
    retrieved_chunks = [chunks[i] for i in I[0]]

    # Combine context
    context = "\n".join(retrieved_chunks)

    # Prompt
    prompt = f"""
Answer the SAP support question using the context below.

Context:
{context}

Question:
{question}
"""

    # Generate answer
    response = generator(
        prompt,
        max_length=200
    )

    answer = response[0]['generated_text']

    # Confidence score
    confidence = float(round((1 / (1 + D[0][0])) * 100, 2))

    return {
        "answer": answer,
        "references": retrieved_chunks,
        "confidence": confidence
    }


if __name__ == "__main__":

    question = input("Ask Question: ")

    result = ask_question(question)

    print("\nAnswer:")
    print(result["answer"])

    print("\nConfidence:")
    print(result["confidence"])

    print("\nReferences:")

    for ref in result["references"]:
        print(ref)