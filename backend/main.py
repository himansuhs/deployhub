from fastapi import FastAPI 

from app.api.routes import health,applications,deployment
from app.api.routes import kubernetes_deploy
from sqlalchemy import select
app = FastAPI(
    title="DeployHub API",
    description="Cloud-Native Internal Developer Platform",
    version="0.1.0"
)

app.include_router(health.router,prefix="/api/v1")
app.include_router(applications.router,prefix="/api/v1")
app.include_router(deployment.router,prefix="/api/v1")
app.include_router(
    kubernetes_deploy.router,
    prefix="/api/v1"
)

@app.get("/")
def home():
    return {
        "message": "Welcome to DeployHub",
        "version": "0.1.0"
    }

# Your browser sends a GET /health request.




# Uvicorn receives the HTTP request.



# FastAPI finds the registered /health route.



# FastAPI executes health_check().



# FastAPI sends the returned data as JSON through Uvicorn.


# uvicorn main:app --reload

# Uvicorn starts a server process.



# It listens on 127.0.0.1:8000 by default.



# It imports app from main.py.



# It waits for HTTP requests.



# When a request arrives, it passes it to FastAP