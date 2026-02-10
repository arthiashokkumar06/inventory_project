from fastapi import FastAPI
from app.routes import router

app = FastAPI(title="Inventory Management API")

app.include_router(router)
@app.get("/")
def root():
    return {"message": "Inventory API is running"}
