from fastapi import APIRouter, Depends, status,HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import select

from app.db.database import get_db
from app.models.application import Application
from app.schemas.application import ApplicationCreate


router = APIRouter()


@router.post("/applications", status_code=status.HTTP_201_CREATED)
def create_application(
    application: ApplicationCreate,
    db: Session = Depends(get_db)
):

    # Step 1: Create an Application database object
    new_application = Application(
        name=application.name,
        repository_url=str(application.repository_url),
        environment=application.environment
    )

    # Step 2: Add the object to the session
    db.add(new_application)

    # Step 3: Save the record in PostgreSQL
    db.commit()

    # Step 4: Load the latest values from PostgreSQL
    db.refresh(new_application)

    # Step 5: Return the response
    return {
        "message": "Application registered successfully",
        "id": new_application.id,
        "name": new_application.name,
        "environment": new_application.environment
    }


@router.get("/applications")
def get_applications(db: Session = Depends(get_db)):

    statement = select(Application)

    applications = db.scalars(statement).all()

    return [
        {
            "id": app.id,
            "name": app.name,
            "repository_url": app.repository_url,
            "environment": app.environment
        }
        for app in applications
    ]
@router.get("/applications/{application_id}")
def get_application(
    application_id: int,
    db: Session = Depends(get_db)
):
    application = db.get(Application, application_id)

    if application is None:
        raise HTTPException(
            status_code=404,
            detail="Application not found"
        )

    return {
        "id": application.id,
        "name": application.name,
        "repository_url": application.repository_url,
        "environment": application.environment
    }
@router.put("/applications/{application_id}")
def update_application(
    application_id: int,
    application: ApplicationCreate,
    db: Session = Depends(get_db)
):
    # 1. Get existing application from PostgreSQL
    existing_application = db.get(Application, application_id)

    # 2. Check whether application exists
    if existing_application is None:
        raise HTTPException(
            status_code=404,
            detail="Application not found"
        )

    # 3. Update existing object with new user data
    existing_application.name = application.name
    existing_application.repository_url = str(application.repository_url)
    existing_application.environment = application.environment

    # 4. Save changes to PostgreSQL
    db.commit()

    # 5. Reload updated data from PostgreSQL
    db.refresh(existing_application)

    # 6. Return updated application
    return {
        "message": "Application updated successfully",
        "id": existing_application.id,
        "name": existing_application.name,
        "repository_url": existing_application.repository_url,
        "environment": existing_application.environment
    }

@router.delete("/applications/{application_id}")
def delete_application(
    application_id: int,
    db: Session = Depends(get_db)
):
    existing_application = db.get(
        Application, application_id
    )

    if existing_application is None:
        raise HTTPException(
            status_code=404,
            detail="Application not found"
        )

    db.delete(existing_application)
    db.commit()

    return {
        "message": "Application deleted successfully",
        "id": application_id
    }