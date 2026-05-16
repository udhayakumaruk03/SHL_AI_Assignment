import json
from fastapi import FastAPI
from pydantic import BaseModel
from typing import List
from vector_db import search

app = FastAPI()
@app.get("/")
def home():
    return {"message": "SHL AI Assignment API is running"}

# -----------------------------
# Request Models
# -----------------------------
class Message(BaseModel):
    role: str
    content: str


class ChatRequest(BaseModel):
    messages: List[Message]


# -----------------------------
# Health API
# -----------------------------
@app.get("/health")
def health():
    return {"status": "ok"}


# -----------------------------
# Chat API
# -----------------------------
@app.post("/chat")
def chat(data: ChatRequest):

    user_text = data.messages[-1].content.lower()

    # -----------------------------
    # Prompt injection / off-topic protection
    # -----------------------------
    blocked = [
        "legal",
        "salary",
        "ignore previous instructions",
        "hack",
        "weather",
        "movie",
        "politics"
    ]

    for word in blocked:

        if word in user_text:

            return {
                "reply": "I only support SHL assessment recommendations and comparisons.",
                "recommendations": [],
                "end_of_conversation": False
            }

    # -----------------------------
    # Clarification handling
    # -----------------------------
    vague_queries = [
        "assessment",
        "test",
        "need assessment"
    ]

    if user_text.strip() in vague_queries:

        return {
            "reply":
            "Can you tell me role, skills, seniority, or job description?",

            "recommendations": [],

            "end_of_conversation": False
        }

    # -----------------------------
    # Comparison
    # -----------------------------
    if "difference" in user_text or "compare" in user_text:

        return {
            "reply":
            "OPQ32r measures personality and workplace behavior, while General Ability Test measures logical reasoning and cognitive ability.",

            "recommendations": [],

            "end_of_conversation": False
        }

    # -----------------------------
    # Semantic Search
    # -----------------------------
    results = []

    search_results = search(user_text)

    if "metadatas" in search_results:

        for item in search_results["metadatas"][0]:

            results.append({
                "name": item["name"],
                "url": item["url"],
                "test_type": item["test_type"]
            })

    # -----------------------------
    # Response
    # -----------------------------
    if len(results) > 0:

        return {
            "reply": "Found matching assessments",
            "recommendations": results,
            "end_of_conversation": False
        }

    return {
        "reply": "Need more information",
        "recommendations": [],
        "end_of_conversation": False
    }