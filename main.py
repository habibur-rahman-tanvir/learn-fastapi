from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

notes = [
  {
    "id": 1,
    "term": "variable",
    "definition": "A name that store a value",
    "js_equivalent": "var / let / const",
    "tags": ["python", "basics"],
    "learned": True
  },
  {
    "id": 2,
    "term": "list",
    "definition": "A  collection of key value pairs",
    "js_equivalent": "Array",
    "tags": ["python", "list", "array"],
    "learned": True
  },
  {
    "id": 3,
    "term": "object",
    "definition": "A ordered collection of value",
    "js_equivalent": "Object",
    "tags": ["python", "basics"],
    "learned": False
  },
  {
    "id": 4,
    "term": "function",
    "definition": "A reusable block of code define with def",
    "js_equivalent": "function",
    "tags": ["python", "basics"],
    "learned": False
  }
]

class Note(BaseModel):
  term: str
  definition: str
  js_equivalent: str | None = None
  tags: list[str] = []
  learned: bool = False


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

@app.post("/terms", status_code=201)
def add_term(note: Note):
  new_note = {"id": len(notes) + 1}
  new_note.update(note.model_dump())
  notes.append(new_note)
  return new_note