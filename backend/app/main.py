from fastapi import FastAPI
from app.routers import jobs
from app.routers import candidates
from app.routers import applications
from app.routers import resumes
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
app.include_router(candidates.router)
app.include_router(applications.router)
app.include_router(resumes.router)
