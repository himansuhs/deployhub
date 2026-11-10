from fastapi import FastAPI

app = FastAPI(
    title="DeployHub API",
    description="Cloud-Native Internal Developer Platform",
    version="0.1.0"
)

@app.get("/")
def home():
    return {
        "message": "Welcome to DeployHub",
        "version": "0.1.0"
    }
@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "deployhub-backend"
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