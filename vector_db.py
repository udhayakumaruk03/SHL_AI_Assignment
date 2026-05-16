from sentence_transformers import SentenceTransformer
import chromadb
import json

client = chromadb.Client()

collection = client.get_or_create_collection("shl")

model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)

with open("catalog.json") as f:
    data=json.load(f)

for i,item in enumerate(data):

    text=item["name"]+" "+item["description"]

    embedding=model.encode(text)

    collection.add(
        ids=[str(i)],
        embeddings=[embedding.tolist()],
        documents=[text],
        metadatas=[item]
    )

print("Embeddings stored")


def search(query):

    query_embedding=model.encode(query)

    result=collection.query(
        query_embeddings=[
            query_embedding.tolist()
        ],
        n_results=3
    )

    return result