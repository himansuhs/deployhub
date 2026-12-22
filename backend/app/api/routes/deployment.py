from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy import select

from app.db.database import get_db
from app.models.application import Application
from app.models.deployment import Deployment
from app.schemas.deployment import DeploymentCreate


router = APIRouter()


@router.post("/deployments", status_code=status.HTTP_201_CREATED)
def create_deployment(
    deployment: DeploymentCreate,
    db: Session = Depends(get_db)
):

    # Check whether the application exists
    application = db.get(
        Application, deployment.application_id
    )

    if application is None:
        raise HTTPException(
            status_code=404,
            detail="Application not found"
        )

    # Create a new deployment object
    new_deployment = Deployment(
        application_id=deployment.application_id,
        version=deployment.version,
        image=deployment.image
    )

    # Save deployment to PostgreSQL
    db.add(new_deployment)
    db.commit()
    db.refresh(new_deployment)

    # Return deployment details
    return {
        "message": "Deployment requested successfully",
        "id": new_deployment.id,
        "application_id": new_deployment.application_id,
        "version": new_deployment.version,
        "image": new_deployment.image,
        "status": new_deployment.status,
        "created_at": new_deployment.created_at
    }

@router.get("/deployments")
def get_deployments(
    db: Session = Depends(get_db)
):
    statement = select(Deployment) #its prepare the query to fetch all deployments from the database

    deployments = db.scalars(statement).all() #it executes the query and retrieves all deployment records from the database.

    return [
        {
            "id": deployment.id,
            "application_id": deployment.application_id,
            "version": deployment.version,
            "image": deployment.image,
            "status": deployment.status,
            "created_at": deployment.created_at
        }
        for deployment in deployments
    ]

@router.get("/applications/{application_id}/deployments")
def get_application_deployments(
    application_id: int,
    db: Session = Depends(get_db)
):

    # Check whether the application exists
    application = db.get(Application, application_id)

    if application is None:
        raise HTTPException(
            status_code=404,
            detail="Application not found"
        )

    # Prepare SELECT query with WHERE condition
    statement = select(Deployment).where(
        Deployment.application_id == application_id
    )

    # Execute query and retrieve matching objects
    deployments = db.scalars(statement).all()

    # Return deployment details
    return [
        {
            "id": deployment.id,
            "application_id": deployment.application_id,
            "version": deployment.version,
            "image": deployment.image,
            "status": deployment.status,
            "created_at": deployment.created_at
        }
        for deployment in deployments
    ]

@router.get("/deployments/{deployment_id}")
def get_deployment(
    deployment_id: int,
    db: Session = Depends(get_db)
):

    # Retrieve deployment using primary key
    deployment = db.get(Deployment, deployment_id)

    # Check whether deployment exists
    if deployment is None:
        raise HTTPException(
            status_code=404,
            detail="Deployment not found"
        )

    # Return deployment details
    return {
        "id": deployment.id,
        "application_id": deployment.application_id,
        "version": deployment.version,
        "image": deployment.image,
        "status": deployment.status,
        "created_at": deployment.created_at
    }