from pathlib import Path

from fastapi import APIRouter
from fastapi.responses import FileResponse


router = APIRouter()

PROJECT_DIR = Path(__file__).resolve().parents[2]


@router.get("/", response_class=FileResponse)
def home():
    return FileResponse(PROJECT_DIR / "index.html")


@router.get("/profile", response_class=FileResponse)
def athlete_profile_page():
    return FileResponse(PROJECT_DIR / "profile.html")


@router.get("/login", response_class=FileResponse)
def login_page():
    return FileResponse(PROJECT_DIR / "login.html")


@router.get("/register", response_class=FileResponse)
def register_page():
    return FileResponse(PROJECT_DIR / "register.html")


@router.get("/dashboard", response_class=FileResponse)
def dashboard_page():
    return FileResponse(PROJECT_DIR / "dashboard.html")