"""
File upload endpoints
"""

from fastapi import APIRouter, UploadFile, File, HTTPException
from fastapi.responses import JSONResponse
from pathlib import Path
from datetime import datetime
from typing import List  # ← ADD THIS LINE
import shutil
import uuid

from app.core.config import settings
from app.models.spectrum import SpectrumFile

router = APIRouter()


@router.post("/file", response_model=SpectrumFile)
async def upload_spectrum_file(file: UploadFile = File(...)):
    """
    Upload a spectrum file (CSV, JCAMP-DX, TXT, SPC)
    """
    # Validate file extension
    allowed_extensions = [".csv", ".jdx", ".dx", ".txt", ".spc"]
    file_ext = Path(file.filename).suffix.lower()

    if file_ext not in allowed_extensions:
        raise HTTPException(
            status_code=400,
            detail=f"Unsupported file type. Allowed: {', '.join(allowed_extensions)}",
        )

    # Generate unique filename
    unique_id = uuid.uuid4().hex[:8]
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    safe_filename = f"{timestamp}_{unique_id}_{file.filename}"

    # Save file
    upload_path = Path(settings.UPLOAD_DIR) / safe_filename
    upload_path.parent.mkdir(parents=True, exist_ok=True)

    try:
        with upload_path.open("wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        file_size = upload_path.stat().st_size

        return SpectrumFile(
            filename=file.filename,
            file_path=str(upload_path),
            upload_time=datetime.now(),
            file_size=file_size,
            file_type=file_ext[1:],  # Remove dot
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"File upload failed: {str(e)}")


@router.post("/multiple")
async def upload_multiple_files(files: List[UploadFile] = File(...)):
    """
    Upload multiple spectrum files
    """
    results = []
    errors = []

    for file in files:
        try:
            result = await upload_spectrum_file(file)
            results.append(result)
        except Exception as e:
            errors.append({"filename": file.filename, "error": str(e)})

    return {
        "uploaded": len(results),
        "failed": len(errors),
        "results": results,
        "errors": errors,
    }


@router.get("/list")
async def list_uploaded_files():
    """
    List all uploaded files
    """
    upload_dir = Path(settings.UPLOAD_DIR)

    if not upload_dir.exists():
        return {"files": []}

    files = []
    for file_path in upload_dir.glob("*"):
        if file_path.is_file():
            files.append(
                {
                    "filename": file_path.name,
                    "file_path": str(file_path),
                    "size": file_path.stat().st_size,
                    "modified": datetime.fromtimestamp(
                        file_path.stat().st_mtime
                    ).isoformat(),
                }
            )

    return {"files": files, "count": len(files)}


@router.delete("/file/{filename}")
async def delete_file(filename: str):
    """
    Delete an uploaded file
    """
    file_path = Path(settings.UPLOAD_DIR) / filename

    if not file_path.exists():
        raise HTTPException(status_code=404, detail="File not found")

    try:
        file_path.unlink()
        return {"message": f"File '{filename}' deleted successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Deletion failed: {str(e)}")
