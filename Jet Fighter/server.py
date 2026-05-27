from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles

BASE_DIR = Path(__file__).resolve().parent
STATIC_DIR = BASE_DIR / "static"

app = FastAPI(title="Jet Fighter Server")
app.mount("/static", StaticFiles(directory=str(STATIC_DIR)), name="static")

# In-memory game state, updated by the server only for /api responses.
game_state = {
    "game": "Jet Fighter",
    "description": "Jet Fighter browser shooter served from static/.",
    "version": "1.0",
    "score": 0,
    "health": 3,
    "lives": 3,
    "status": "ready",
}


@app.get("/", response_class=HTMLResponse)
def home():
    index_path = STATIC_DIR / "index.html"
    return HTMLResponse(index_path.read_text(encoding="utf-8"))


@app.get("/api")
def api_status():
    return JSONResponse(content=game_state)
