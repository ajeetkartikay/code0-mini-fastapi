from fastapi import FastAPI

from app.routes import router

app = FastAPI(title="Mini")
app.include_router(router)
