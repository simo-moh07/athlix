from fastapi import FastAPI

app = FastAPI(title="ATHLIX")


@app.get("/")
def home():
    return {"message": "ATHLIX backend is running"}