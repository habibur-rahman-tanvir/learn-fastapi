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
    "tags": ["python", "list", "array"],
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

@app.get("/")
def root():
  return {"message": "Learning nootbook api with fastapi"}

@app.get("/terms")
def get_terms(tag: str | None = None, q: str | None = None):
  result = []
  for note in notes:
    if tag and tag not in note["tags"]:
      continue
    if q and q.lower() not in note["term"].lower():
      continue
    result.append(note)
  return result

@app.get("/terms/{term_id}")
def get_term_by_id(term_id: int):
  for note in notes:
    if note["id"] == term_id:
      return note
  return {"message": "Term not found"}