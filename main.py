import uvicorn
from fastapi import FastAPI
from core.scheduler import start_scheduler
from core.scheduler import scheduled_job

app = FastAPI(title="SecSentry API", description="Automated Security Auditing Agent")

@app.on_event("startup")
def on_startup():
    print("Initializing SecSentry background services...")
    start_scheduler()

@app.get("/")
def health_check():
    return {"status": "running", "engine": "Atlas+Agent"}

@app.post("/trigger")
def manual_trigger():
    scheduled_job()
    return {"status": "Audit triggered manually."}

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
