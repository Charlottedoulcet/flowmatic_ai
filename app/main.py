from fastapi import FastAPI

from app.routers import health

app = FastAPI(title="flowmatic-ai")
app.include_router(health.router)
