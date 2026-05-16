# SHL AI Assessment Recommendation System

## Features
- Assessment recommendations
- Clarification for vague requests
- Personality refinement
- Assessment comparison
- Prompt injection protection
- Semantic search using ChromaDB
- FastAPI backend with Swagger UI

## Project Structure

SHL_AI_Assignment/
├── app.py
├── vector_db.py
├── chatbot.py
├── catalog.json
├── requirements.txt
├── README.md

## Setup

Create virtual environment:

```bash
python -m venv venv
```

Activate:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Generate embeddings:

```bash
python vector_db.py
```

Run API:

```bash
python -m uvicorn app:app --reload
```

Open Swagger:

```text
http://127.0.0.1:8000/docs
```

## Sample Request

```json
{
  "messages":[
    {
      "role":"user",
      "content":"Need backend developer assessment with Java and reasoning skills"
    }
  ]
}
```