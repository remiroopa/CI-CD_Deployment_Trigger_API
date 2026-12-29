
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

import crud
import schemas
from database import get_db

router = APIRouter(
    prefix="/webhook",
    tags=["Webhook"]
)


# Simulated GitHub push webhook
@router.post("/push")
def github_push(data: schemas.PushWebhook, db: Session = Depends(get_db)):
    project = crud.get_project(db, data.project_id)

    if not project:
        raise HTTPException(status_code=404, detail="Project not found")

    deployment = crud.process_webhook(
        db,
        data.project_id,
        data.commit_id
    )

    if not deployment:
        raise HTTPException(
            status_code=404,
            detail="No pending deployment found for this project"
        )

    return {
        "message": "Deployment completed successfully",
        "deployment_id": deployment.id,
        "project_id": deployment.project_id,
        "status": deployment.status,
        "commit_id": deployment.commit_id,
        "completed_at": deployment.completed_at
    }
