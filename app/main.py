from fastapi import FastAPI

app = FastAPI(
    title="CreatorDesk",
    description="Unified Creator Management Platform",
    version="0.1.0"
)

@app.get("/")
def root():
    return {"message": "CreatorDesk API is running"}