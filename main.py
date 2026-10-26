from pathlib import Path

from fastapi.staticfiles import StaticFiles
from fastapi import FastAPI
from fastapi.responses import FileResponse

app = FastAPI(title="ATHLIX")
PROJECT_DIR = Path(__file__).resolve().parent
app.mount(
    "/static",
    StaticFiles(directory=PROJECT_DIR / "static"),
    name="static",
)

@app.get("/", response_class=FileResponse)
def home():
    return FileResponse(PROJECT_DIR / "index.html")


@app.get("/api/health")
def health():
    return {"message": "ATHLIX backend is running"}

@app.get("/api/sports")
def get_sports():
    return {"sports": ["Boxing", "Football", "Cycling"]}