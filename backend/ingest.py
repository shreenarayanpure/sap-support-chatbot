import pandas as pd
from langchain_text_splitters import RecursiveCharacterTextSplitter
from sentence_transformers import SentenceTransformer
import faiss
import os
import pickle
import numpy as np

documents = []

folder_path = "data"

print("Checking Excel files...")

for file in os.listdir(folder_path):

    print("Found file:", file)

    if file.endswith(".xlsx"):

        file_path = os.path.join(folder_path, file)

        print("Loading:", file_path)

        df = pd.read_excel(file_path)

        print("Columns:", df.columns)

        # Convert all rows into text
        for _, row in df.iterrows():

            row_text = " ".join([str(value) for value in row.values])

            documents.append(row_text)

print("Documents loaded:", len(documents))

if len(documents) == 0:
    print("No Excel documents found!")
    exit()

splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50
)

chunks = splitter.create_documents(documents)

print("Chunks created:", len(chunks))

texts = [chunk.page_content for chunk in chunks]

model = SentenceTransformer('all-MiniLM-L6-v2')

embeddings = model.encode(texts)

embeddings = np.array(embeddings)

os.makedirs("vectorstore", exist_ok=True)

index = faiss.IndexFlatL2(len(embeddings[0]))

index.add(embeddings)

faiss.write_index(index, "vectorstore/index.faiss")

with open("vectorstore/chunks.pkl", "wb") as f:
    pickle.dump(texts, f)

print("Ingestion completed successfully")