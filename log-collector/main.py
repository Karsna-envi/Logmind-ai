from fastapi import FastAPI
from pydantic import BaseModel
from datetime import datetime

app = FastAPI()

class LogEvent(BaseModel):
    level: str
    message: str
    source: str

logs = []

@app.post("/collect")
def collect_log(log: LogEvent):
    log_entry = {
        "timestamp": datetime.utcnow().isoformat(),
        "level": log.level,
        "message": log.message,
        "source": log.source
    }
    logs.append(log_entry)
    return {"status": "log received"}

@app.get("/logs")
def get_logs():
    return logs
