from fastapi import FastAPI, HTTPException, UploadFile
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.trustedhost import TrustedHostMiddleware
from matchlab.catalog import ROOT
from matchlab.schema import Query, Preferences
from matchlab.engine import engine
from matchlab.agent import suggest, Turn
from matchlab.pdf import extract
from matchlab.memory import Memory
import os

app = FastAPI(title="MatchLab", version="1.0")
app.add_middleware(TrustedHostMiddleware, allowed_hosts=["localhost","127.0.0.1","testserver"])
app.mount("/assets", StaticFiles(directory=ROOT / "web", check_dir=False))
memory = Memory(os.getenv("MATCHLAB_DB", str(ROOT / "memory.sqlite")))


@app.get("/")
def home():
    return FileResponse(ROOT / "web/index.html")


@app.post("/api/compare")
def compare(query: Query):
    return engine().compare(query)


@app.get("/api/report")
def report():
    return FileResponse(ROOT / "data/report.json")


@app.get("/api/cases")
def scenarios():
    return FileResponse(ROOT / "data/cases.json")


@app.post("/api/pdf")
def parse(file: UploadFile):
    try:
        return {"text": extract(file.file.read(3_000_001))}
    except ValueError as error:
        raise HTTPException(422, str(error))


@app.get("/api/history")
def history():
    return memory.read()


@app.post("/api/history")
def save(prefs: Preferences):
    memory.save(prefs)
    return memory.read()


@app.delete("/api/history")
def forget():
    memory.clear()
    return []


@app.post("/api/propose")
def propose(turn: Turn):
    if not os.getenv("MATCHLAB_KEY"):
        raise HTTPException(503, "Set MATCHLAB_KEY and restart to enable AI suggestions.")
    try:
        return suggest(turn)
    except Exception:
        raise HTTPException(502, "Could not validate the model response. Preferences unchanged.")
