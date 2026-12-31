from fastapi import APIRouter, Depends, HTTPException, Query
from mysql.connector import IntegrityError, Error

from app.database.conn import get_db

from app.schemas.candidate_schema import (
    CandidateCreate,
    CandidateUpdate,
    CandidateResponse
)

from app.services import candidate_service


router = APIRouter(
    prefix="/candidates",
    tags=["Candidates"]
)


@router.post("/", response_model=CandidateResponse, status_code=201)
def create_candidate(
    candidate: CandidateCreate,
    connection=Depends(get_db)
):

    try:
        result = candidate_service.create_candidate(
            connection,
            candidate.model_dump()
        )

        return result

    except IntegrityError:
        raise HTTPException(
            status_code=409,
            detail="Candidate email already exists or violates a database constraint"
        )

    except Error:
        raise HTTPException(
            status_code=500,
            detail="Database error while creating candidate"
        )


@router.get("/", response_model=list[CandidateResponse])
def get_all_candidates(
    limit: int = Query(default=20, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
    connection=Depends(get_db)
):

    return candidate_service.get_all_candidates(
        connection,
        limit,
        offset
    )


@router.get("/{candidate_id}", response_model=CandidateResponse)
def get_candidate(
    candidate_id: int,
    connection=Depends(get_db)
):

    result = candidate_service.get_candidate_by_id(
        connection,
        candidate_id
    )

    if result is None:
        raise HTTPException(
            status_code=404,
            detail="Candidate not found"
        )

    return result


@router.put("/{candidate_id}", response_model=CandidateResponse)
def update_candidate(
    candidate_id: int,
    candidate: CandidateUpdate,
    connection=Depends(get_db)
):

    try:
        result = candidate_service.update_candidate(
            connection,
            candidate_id,
            candidate.model_dump(exclude_unset=True)
        )

        if result is None:
            raise HTTPException(
                status_code=404,
                detail="Candidate not found or no update fields provided"
            )

        return result

    except IntegrityError:
        raise HTTPException(
            status_code=409,
            detail="Candidate email already exists"
        )

    except Error:
        raise HTTPException(
            status_code=500,
            detail="Database error while updating candidate"
        )


@router.delete("/{candidate_id}")
def delete_candidate(
    candidate_id: int,
    connection=Depends(get_db)
):

    try:
        deleted = candidate_service.delete_candidate(
            connection,
            candidate_id
        )

        if not deleted:
            raise HTTPException(
                status_code=404,
                detail="Candidate not found"
            )

        return {
            "message": "Candidate deleted successfully",
            "candidate_id": candidate_id
        }

    except IntegrityError:
        raise HTTPException(
            status_code=409,
            detail="Cannot delete candidate because applications are associated with this candidate"
        )

