
from pydantic import BaseModel, ConfigDict
from datetime import datetime
from typing import Optional


# Project schemas
class ProjectCreate(BaseModel):
    name: str
    description: Optional[str] = None
    github_url: str


class ProjectUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    github_url: Optional[str] = None


class ProjectResponse(BaseModel):
    id: int
    name: str
    description: Optional[str]
    github_url: str

    model_config = ConfigDict(from_attributes=True)


# Deployment schemas
class DeploymentCreate(BaseModel):
    project_id: int


class DeploymentResponse(BaseModel):
    id: int
    project_id: int
    status: str
    commit_id: Optional[str]
    created_at: datetime
    completed_at: Optional[datetime]

    model_config = ConfigDict(from_attributes=True)


# Webhook schema
class PushWebhook(BaseModel):
    project_id: int
    commit_id: str
