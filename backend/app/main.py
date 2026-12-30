from fastapi import FastAPI
from app.routers import jobs

app = FastAPI(
    title="IntelliHire API",
    description="ML-Powered Recruitment Intelligence Platform",
    version = '1.0.0'
)

@app.get("/")
def home():
    return {
        'message': 'Welcome to IntelliHire',
        'status' : 'running'
    }

@app.get("/health")
def health():
    return {
        'status' : 'healthy'
    }


app.include_router(jobs.router)
