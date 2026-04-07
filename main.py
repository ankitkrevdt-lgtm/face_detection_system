"""
OfficeBook - FastAPI Face Attendance System
Run: uvicorn main:app --reload --port 8000
"""

import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse

import core.models as models
from routers import attendance, register, train, manage, utils

app = FastAPI(
    title="OfficeBook Face Attendance",
    version="2.0.0",
    docs_url="/docs",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(attendance.router)
app.include_router(register.router)
app.include_router(train.router)
app.include_router(manage.router)
app.include_router(utils.router)

@app.on_event("startup")
async def startup():
    os.makedirs("dataset", exist_ok=True)
    loaded = models.load()
    print(f"[startup] Models loaded: {loaded}")

    try:
        from routers.utils import client
        client.admin.command("ping")
        print("[startup] MongoDB connected successfully")
    except Exception as e:
        print(f"[startup] MongoDB connection failed: {e}")

@app.get("/", response_class=HTMLResponse)
async def dashboard():
    with open("static/index.html", "r", encoding="utf-8") as f:
        return f.read()

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)