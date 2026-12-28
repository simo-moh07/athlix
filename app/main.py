from pathlib import Path
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from app.routers import pages, profiles
from app.routers import auth
from app.routers import training
from app.routers import progress
from app.database.operations import initialize_database
from app.routers import recommendations


app = FastAPI(title="ATHLIX")

initialize_database()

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
app.include_router(training.router)
app.include_router(progress.router)
app.include_router(recommendations.router)