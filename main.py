from fastapi import FastAPI

app = FastAPI()

notes = [
  {
    "id": 1,
    "term": "variable",
    "definition": "A name that store a value",
    "js-equivalent": "var / let / const",
    "tags": ["python", "basics"],
    "learned": True
  },
  {
    "id": 2,
    "term": "list",
    "definition": "A  collection of key value pairs",
    "js-equivalent": "Array",
    "tags": ["python", "basics"],
    "learned": True
  },
  {
    "id": 3,
    "term": "object",
    "definition": "A ordered collection of value",
    "js-equivalent": "Object",
    "tags": ["python", "basics"],
    "learned": False
  },
  {
    "id": 4,
    "term": "function",
    "definition": "A reusable block of code define with def",
    "js-equivalent": "function",
    "tags": ["python", "basics"],
    "learned": False
  }
]

# def find_term(notes: list, name: str):
#   for note in notes:
#     if note["term"] == name:
#       return note

@app.get("/")
def root():
  return {"message": "Learning nootbook api with fastapi"}

@app.get("/terms")
def get_terms():
  return notes