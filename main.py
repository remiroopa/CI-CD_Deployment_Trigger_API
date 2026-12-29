
from fastapi import FastAPI

from database import engine, Base
from routers import projects, deployments, webhook

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="GitHub-Style CI/CD Deployment API",
    description="API for project management and simulated CI/CD deployment",
    version="1.0.0"
)

# Register routers
app.include_router(projects.router)
app.include_router(deployments.router)
app.include_router(webhook.router)


@app.get("/")
def home():
    return {
        "message": "Welcome to CI/CD Deployment API",
        "status": "Running"
    }
