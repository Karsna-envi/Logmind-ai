from fastapi import FastAPI
import json
import time

app = FastAPI()

@app.get("/")
def root():
    log = {
        "service": "app-service",
        "level": "INFO",
        "event": "homepage_access",
        "timestamp": time.time()
    }

    print(json.dumps(log))

    return {"message": "Hello from Kubernetes 🚀"}
