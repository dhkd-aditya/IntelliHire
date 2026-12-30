from fastapi import APIRouter, Depends, HTTPException, Query
from mysql.connector import IntegrityError, Error
from app.database.conn import get_db
from app.schemas.job_schema import (
    JobCreate,
    JobUpdate,
    JobResponse
)
from app.services import job_service

router = APIRouter(
    prefix="/jobs",
    tags=["Jobs"]
)



@router.post("/", response_model=JobResponse, status_code=201)
def create_job(job: JobCreate, connection=Depends(get_db)):

    try:

        result = job_service.create_job(
            connection,
            job.model_dump()
        )

        return result

    except IntegrityError:

        raise HTTPException(
            status_code=400,
            detail="Invalid recruiter user_id"
        )

    except Error:

        raise HTTPException(
            status_code=500,
            detail="Database error while creating job"
        )



@router.get("/", response_model=list[JobResponse])
def get_all_jobs(
    limit: int = Query(default=20, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
    connection=Depends(get_db)
):

    return job_service.get_all_jobs(
        connection,
        limit,
        offset
    )



@router.get("/{job_id}", response_model=JobResponse)
def get_job(job_id: int, connection=Depends(get_db)):

    result = job_service.get_job_by_id(
        connection,
        job_id
    )

    if result is None:

        raise HTTPException(
            status_code=404,
            detail="Job not found"
        )

    return result



@router.put("/{job_id}", response_model=JobResponse)
def update_job(
    job_id: int,
    job: JobUpdate,
    connection=Depends(get_db)
):

    try:

        result = job_service.update_job(
            connection,
            job_id,
            job.model_dump(exclude_unset=True)
        )

        if result is None:

            raise HTTPException(
                status_code=404,
                detail="Job not found or no update fields provided"
            )

        return result

    except Error:

        raise HTTPException(
            status_code=400,
            detail="Database error while updating job"
        )



@router.delete("/{job_id}")
def delete_job(job_id: int, connection=Depends(get_db)):

    try:

        deleted = job_service.delete_job(
            connection,
            job_id
        )

        if not deleted:

            raise HTTPException(
                status_code=404,
                detail="Job not found"
            )

        return {
            "message": "Job deleted successfully",
            "job_id": job_id
        }

    except IntegrityError:

        raise HTTPException(
            status_code=409,
            detail="Cannot delete this job because applications are associated with it"
        )

