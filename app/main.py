from pathlib import Path
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from app.routers import pages, profiles
from app.routers import auth


app = FastAPI(title="ATHLIX")

PROJECT_DIR = Path(__file__).resolve().parents[1]

# Serve CSS and JavaScript files
app.mount(
    "/static",
    StaticFiles(directory=PROJECT_DIR / "static"),
    name="static",
)

# Register website routes
app.include_router(pages.router)

# Register athlete API routes
app.include_router(profiles.router)

app.include_router(auth.router)