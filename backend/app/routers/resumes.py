from pathlib import Path

from fastapi import APIRouter, Depends, File, HTTPException, UploadFile
from mysql.connector import Error

from app.database.conn import get_db
from app.services import resume_service
from app.utils.resume_utils import save_resume
from app.config import RESUME_STORAGE_DIR


router = APIRouter(
    prefix="/candidates",
    tags=["Resume Management"]
)


def remove_stored_resume(relative_path):
    """Delete a previously stored resume safely."""

    if not relative_path:
        return

    filename = Path(relative_path).name
    file_path = (RESUME_STORAGE_DIR / filename).resolve()
    storage_directory = RESUME_STORAGE_DIR.resolve()

   
    if file_path.parent == storage_directory and file_path.exists():
        file_path.unlink()


@router.post("/{candidate_id}/resume")
async def upload_candidate_resume(
    candidate_id: int,
    file: UploadFile = File(...),
    connection=Depends(get_db)
):

    if candidate_id <= 0:
        raise HTTPException(
            status_code=400,
            detail="Invalid candidate ID"
        )

    saved_file = await save_resume(file)

    try:
        result = resume_service.update_candidate_resume(
            connection,
            candidate_id,
            saved_file["file_path"]
        )


        if result is None:
            remove_stored_resume(saved_file["file_path"])

            raise HTTPException(
                status_code=404,
                detail="Candidate not found"
            )

       
        old_resume_path = result["old_resume_path"]

        if old_resume_path:
              remove_stored_resume(old_resume_path)

        return {
            "message": "Resume uploaded successfully",
            "candidate_id": candidate_id,
            "filename": saved_file["filename"],
            "size_bytes": saved_file["size"]
        }

    except HTTPException:
        raise

    except Error:
        remove_stored_resume(saved_file["file_path"])

        raise HTTPException(
            status_code=500,
            detail="Database error while saving resume information"
        )

    except Exception:
        remove_stored_resume(saved_file["file_path"])
        raise