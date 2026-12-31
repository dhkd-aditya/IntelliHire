from fastapi import APIRouter, Depends, HTTPException, Query
from mysql.connector import IntegrityError, Error

from app.database.conn import get_db

from app.schemas.application_schema import (
    ApplicationCreate,
    ApplicationStatusUpdate,
    ApplicationResponse
)

from app.services import application_service


router = APIRouter(
    prefix="/applications",
    tags=["Applications"]
)


@router.post("/", response_model=ApplicationResponse, status_code=201)
def create_application(
    application: ApplicationCreate,
    connection=Depends(get_db)
):

    try:
        result = application_service.create_application(
            connection,
            application.model_dump()
        )

        return result

    except IntegrityError as error:

        if error.errno == 1062:
            raise HTTPException(
                status_code=409,
                detail="This candidate has already applied to this job"
            )

        if error.errno == 1452:
            raise HTTPException(
                status_code=404,
                detail="Candidate or job does not exist"
            )

        raise HTTPException(
            status_code=400,
            detail="Application violates a database constraint"
        )

    except Error:
        raise HTTPException(
            status_code=500,
            detail="Database error while creating application"
        )


@router.get("/", response_model=list[ApplicationResponse])
def get_all_applications(
    limit: int = Query(default=20, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
    candidate_id: int | None = Query(default=None, gt=0),
    job_id: int | None = Query(default=None, gt=0),
    status: str | None = Query(default=None),
    connection=Depends(get_db)
):

    valid_statuses = {
        "applied",
        "under_review",
        "shortlisted",
        "rejected",
        "interview",
        "hired"
    }

    if status is not None and status not in valid_statuses:
        raise HTTPException(
            status_code=422,
            detail="Invalid application status"
        )

    return application_service.get_all_applications(
        connection,
        limit,
        offset,
        candidate_id,
        job_id,
        status
    )


@router.get("/{application_id}", response_model=ApplicationResponse)
def get_application(
    application_id: int,
    connection=Depends(get_db)
):

    result = application_service.get_application_by_id(
        connection,
        application_id
    )

    if result is None:
        raise HTTPException(
            status_code=404,
            detail="Application not found"
        )

    return result


@router.patch("/{application_id}/status", response_model=ApplicationResponse)
def update_application_status(
    application_id: int,
    application: ApplicationStatusUpdate,
    connection=Depends(get_db)
):

    try:
        result = application_service.update_application_status(
            connection,
            application_id,
            application.status
        )

        if result is None:
            raise HTTPException(
                status_code=404,
                detail="Application not found"
            )

        return result

    except Error:
        raise HTTPException(
            status_code=500,
            detail="Database error while updating application"
        )


@router.delete("/{application_id}")
def delete_application(
    application_id: int,
    connection=Depends(get_db)
):

    try:
        deleted = application_service.delete_application(
            connection,
            application_id
        )

        if not deleted:
            raise HTTPException(
                status_code=404,
                detail="Application not found"
            )

        return {
            "message": "Application deleted successfully",
            "application_id": application_id
        }

    except IntegrityError:
        raise HTTPException(
            status_code=409,
            detail="Cannot delete application because dependent records exist"
        )