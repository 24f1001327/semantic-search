import os
import numpy as np
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def get_embeddings(texts):
    response = client.embeddings.create(
        model="text-embedding-3-small",
        input=texts
    )

    return [item.embedding for item in response.data]

def rank(query, candidates):

    embeddings = get_embeddings([query] + candidates)

    query_emb = np.array(embeddings[0])

    candidate_embs = np.array(embeddings[1:])

    # normalize
    query_emb /= np.linalg.norm(query_emb)

    candidate_embs /= np.linalg.norm(
        candidate_embs,
        axis=1,
        keepdims=True
    )

    similarities = candidate_embs @ query_emb

    top3 = np.argsort(-similarities)[:3]

    return {
        "ranking": top3.tolist()
    }

