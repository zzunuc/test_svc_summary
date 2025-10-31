# svc_summary/app/main.py
import uvicorn
from fastapi import FastAPI
from .router import router as summary_router

app = FastAPI(title="Summary Service !!!")
app.include_router(summary_router)

if __name__ == "__main__":
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)
