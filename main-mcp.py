
import json
import os
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("notes-server")

NOTES_FILE = "notes.json"


def _load_notes() -> list[dict]:
    if not os.path.exists(NOTES_FILE):
        return []
    with open(NOTES_FILE, "r") as f:
        return json.load(f)


def _save_notes(notes: list[dict]) -> None:
    with open(NOTES_FILE, "w") as f:
        json.dump(notes, f, indent=2)


@mcp.tool()
def add_note(title: str, content: str) -> str:
    notes = _load_notes()
    notes.append({"title": title, "content": content})
    _save_notes(notes)
    return f"Saved note: '{title}'"


@mcp.tool()
def list_notes() -> str:
    notes = _load_notes()
    if not notes:
        return "No notes saved yet."
    return "\n".join(f"- {n['title']}" for n in notes)


@mcp.tool()
def search_notes(keyword: str) -> str:
    notes = _load_notes()
    keyword_lower = keyword.lower()
    matches = [
        n for n in notes
        if keyword_lower in n["title"].lower() or keyword_lower in n["content"].lower()
    ]
    if not matches:
        return f"No notes matched '{keyword}'."
    return "\n\n".join(f"{n['title']}:\n{n['content']}" for n in matches)

if __name__ == "__main__":
    mcp.run()