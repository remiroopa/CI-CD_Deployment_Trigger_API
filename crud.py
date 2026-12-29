
from sqlalchemy.orm import Session
from datetime import datetime, timezone

import models
import schemas


# Create project
def create_project(db: Session, project: schemas.ProjectCreate):
    db_project = models.Project(**project.model_dump())
    db.add(db_project)
    db.commit()
    db.refresh(db_project)
    return db_project


# Get all projects
def get_projects(db: Session):
    return db.query(models.Project).all()


# Get project by ID
def get_project(db: Session, project_id: int):
    return db.query(models.Project).filter(
        models.Project.id == project_id
    ).first()


# Update project
def update_project(db: Session, project_id: int, project: schemas.ProjectUpdate):
    db_project = get_project(db, project_id)

    if db_project:
        update_data = project.model_dump(exclude_unset=True)

        for key, value in update_data.items():
            setattr(db_project, key, value)

        db.commit()
        db.refresh(db_project)

    return db_project


# Delete project
def delete_project(db: Session, project_id: int):
    db_project = get_project(db, project_id)

    if db_project:
        db.delete(db_project)
        db.commit()

    return db_project


# Create deployment
def create_deployment(db: Session, project_id: int):
    db_deployment = models.Deployment(project_id=project_id)
    db.add(db_deployment)
    db.commit()
    db.refresh(db_deployment)
    return db_deployment


# Get all deployments
def get_deployments(db: Session):
    return db.query(models.Deployment).all()


# Get deployment by ID
def get_deployment(db: Session, deployment_id: int):
    return db.query(models.Deployment).filter(
        models.Deployment.id == deployment_id
    ).first()


# Get project deployment history
def get_project_deployments(db: Session, project_id: int):
    return db.query(models.Deployment).filter(
        models.Deployment.project_id == project_id
    ).all()


# Process push webhook
def process_webhook(db: Session, project_id: int, commit_id: str):
    deployment = db.query(models.Deployment).filter(
        models.Deployment.project_id == project_id,
        models.Deployment.status == "PENDING"
    ).order_by(models.Deployment.created_at.desc()).first()

    if deployment:
        deployment.status = "DEPLOYED"
        deployment.commit_id = commit_id
        deployment.completed_at = datetime.now(timezone.utc)

        db.commit()
        db.refresh(deployment)

    return deployment
