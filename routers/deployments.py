
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

import crud
import schemas
from database import get_db

router = APIRouter(
    prefix="/deployments",
    tags=["Deployments"]
)


# Create a new deployment
@router.post("/", response_model=schemas.DeploymentResponse, status_code=201)
def create_deployment(data: schemas.DeploymentCreate, db: Session = Depends(get_db)):
    project = crud.get_project(db, data.project_id)

    if not project:
        raise HTTPException(status_code=404, detail="Project not found")

    return crud.create_deployment(db, data.project_id)


# List all deployments
@router.get("/", response_model=list[schemas.DeploymentResponse])
def get_deployments(db: Session = Depends(get_db)):
    return crud.get_deployments(db)


# Get deployment by ID
@router.get("/{deployment_id}", response_model=schemas.DeploymentResponse)
def get_deployment(deployment_id: int, db: Session = Depends(get_db)):
    deployment = crud.get_deployment(db, deployment_id)

    if not deployment:
        raise HTTPException(status_code=404, detail="Deployment not found")

    return deployment


# Get deployment history for a project
@router.get("/project/{project_id}/history", response_model=list[schemas.DeploymentResponse])
def get_project_history(project_id: int, db: Session = Depends(get_db)):
    project = crud.get_project(db, project_id)

    if not project:
        raise HTTPException(status_code=404, detail="Project not found")

    return crud.get_project_deployments(db, project_id)
