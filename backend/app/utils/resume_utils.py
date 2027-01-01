import uuid
from pathlib import Path

from fastapi import HTTPException, UploadFile

from app.config import (
    RESUME_STORAGE_DIR,
    MAX_RESUME_SIZE,
    ALLOWED_RESUME_EXTENSIONS
)


async def save_resume(upload_file: UploadFile):
    original_filename = upload_file.filename or ""

   
    extension = Path(original_filename).suffix.lower()

    if extension not in ALLOWED_RESUME_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail="Only PDF resumes are allowed"
        )

    unique_filename = f"{uuid.uuid4().hex}.pdf"

    RESUME_STORAGE_DIR.mkdir(parents=True, exist_ok=True)

    final_path = RESUME_STORAGE_DIR / unique_filename
    temporary_path = RESUME_STORAGE_DIR / f"{unique_filename}.part"

    total_size = 0
    first_chunk = True

    try:
        with temporary_path.open("wb") as file:
            while True:
                chunk = await upload_file.read(1024 * 1024)

                if not chunk:
                    break

                total_size += len(chunk)

                
                if total_size > MAX_RESUME_SIZE:
                    raise HTTPException(
                        status_code=413,
                        detail="Resume must be smaller than 5 MB"
                    )

              
                if first_chunk:
                    first_chunk = False

                    if not chunk.startswith(b"%PDF-"):
                        raise HTTPException(
                            status_code=400,
                            detail="Uploaded file is not a valid PDF"
                        )

                file.write(chunk)

        if total_size == 0:
            raise HTTPException(
                status_code=400,
                detail="Uploaded file is empty"
            )

        
        temporary_path.replace(final_path)

        relative_path = f"storage/resumes/{unique_filename}"

        return {
            "file_path": relative_path,
            "filename": unique_filename,
            "size": total_size
        }

    except Exception:
        if temporary_path.exists():
            temporary_path.unlink()

        if final_path.exists():
            final_path.unlink()

        raise

    finally:
        await upload_file.close()