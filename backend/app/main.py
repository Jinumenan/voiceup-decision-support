from fastapi import FastAPI
from app.database import Base, engine
from app.routers.complaints_router import router as complaints_router
from app.routers.officer_router import router as officer_router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="VoiceUp Decision Support API")

app.include_router(complaints_router)
app.include_router(officer_router)

@app.get("/health")
def health_check():
    return {"status": "OK"}
