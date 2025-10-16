"""
Database management endpoints
"""

from fastapi import APIRouter, HTTPException
from fastapi.responses import JSONResponse
from pathlib import Path
from typing import List, Dict  # ← ADD Dict HERE
from datetime import datetime  # ← ADD THIS LINE
import json
import requests

from app.core.config import settings

router = APIRouter()


@router.get("/list")
async def list_databases():
    """
    List all available reference databases
    """
    db_dir = Path(settings.DATABASE_DIR)
    db_dir.mkdir(parents=True, exist_ok=True)

    databases = []
    for db_file in db_dir.glob("*.json"):
        try:
            with db_file.open("r") as f:
                data = json.load(f)
                databases.append(
                    {
                        "name": db_file.stem,
                        "filename": db_file.name,
                        "path": str(db_file),
                        "spectra_count": len(data.get("spectra", [])),
                        "size": db_file.stat().st_size,
                    }
                )
        except Exception as e:
            databases.append(
                {
                    "name": db_file.stem,
                    "filename": db_file.name,
                    "path": str(db_file),
                    "error": str(e),
                }
            )

    return {"databases": databases, "count": len(databases)}


@router.get("/load/{database_name}")
async def load_database(database_name: str):
    """
    Load a specific database
    """
    db_path = Path(settings.DATABASE_DIR) / f"{database_name}.json"

    if not db_path.exists():
        raise HTTPException(
            status_code=404, detail=f"Database '{database_name}' not found"
        )

    try:
        with db_path.open("r") as f:
            data = json.load(f)

        # Extract unique polymer names (handle both 'polymer' at top level and in metadata)
        polymers = []
        for spectrum in data.get("spectra", []):
            if "polymer" in spectrum:
                polymers.append(spectrum["polymer"])
            elif "metadata" in spectrum and "polymer" in spectrum["metadata"]:
                polymers.append(spectrum["metadata"]["polymer"])

        return {
            "name": database_name,
            "spectra_count": len(data.get("spectra", [])),
            "wavenumber_range": (
                [
                    min(data.get("common_wavenumbers", [])),
                    max(data.get("common_wavenumbers", [])),
                ]
                if data.get("common_wavenumbers")
                else None
            ),
            "polymers": list(set(polymers)),
        }
    except Exception as e:
        raise HTTPException(
            status_code=500, detail=f"Failed to load database: {str(e)}"
        )


@router.post("/create")
async def create_database(name: str, description: str = ""):
    """
    Create a new empty database
    """
    db_path = Path(settings.DATABASE_DIR) / f"{name}.json"

    if db_path.exists():
        raise HTTPException(status_code=400, detail="Database already exists")

    db_structure = {
        "name": name,
        "description": description,
        "created": datetime.now().isoformat(),
        "version": "1.0.0",
        "common_wavenumbers": list(range(400, 4001, 4)),
        "spectra": [],
    }

    try:
        with db_path.open("w") as f:
            json.dump(db_structure, f, indent=2)

        return {
            "message": f"Database '{name}' created successfully",
            "path": str(db_path),
        }
    except Exception as e:
        raise HTTPException(
            status_code=500, detail=f"Failed to create database: {str(e)}"
        )


@router.post("/download/ftir-plastics")
async def download_ftir_plastics_db():
    """
    Download FTIR-Plastics database from Zenodo
    """
    zenodo_url = "https://zenodo.org/record/5747948/files/FTIR_Plastics_database.zip"

    try:
        # This is a placeholder - actual implementation would download and extract
        return {
            "message": "FTIR-Plastics database download started",
            "status": "pending",
            "url": zenodo_url,
            "note": "Download functionality requires implementation",
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Download failed: {str(e)}")


@router.get("/demo")
async def create_demo_database():
    """
    Create a demo database with sample spectra
    """
    demo_db = {
        "name": "demo_polymers",
        "description": "Demo database with common polymers",
        "version": "1.0.0",
        "common_wavenumbers": list(range(400, 4001, 4)),
        "spectra": [
            {
                "id": "HDPE_001",
                "polymer": "HDPE",
                "technique": "FTIR",
                "wavenumbers": list(range(400, 4001, 4)),
                "intensities": [0.1] * 901,  # Placeholder
                "metadata": {
                    "grade": "injection_molding",
                    "density": "0.952 g/cm³",
                    "source": "demo",
                },
            },
            {
                "id": "PET_001",
                "polymer": "PET",
                "technique": "FTIR",
                "wavenumbers": list(range(400, 4001, 4)),
                "intensities": [0.2] * 901,  # Placeholder
                "metadata": {"application": "bottle_grade", "source": "demo"},
            },
            {
                "id": "PVC_001",
                "polymer": "PVC",
                "technique": "FTIR",
                "wavenumbers": list(range(400, 4001, 4)),
                "intensities": [0.15] * 901,  # Placeholder
                "metadata": {"type": "rigid", "source": "demo"},
            },
        ],
    }

    db_path = Path(settings.DATABASE_DIR) / "demo_polymers.json"

    try:
        with db_path.open("w") as f:
            json.dump(demo_db, f, indent=2)

        return {
            "message": "Demo database created successfully",
            "path": str(db_path),
            "spectra_count": len(demo_db["spectra"]),
        }
    except Exception as e:
        raise HTTPException(
            status_code=500, detail=f"Failed to create demo database: {str(e)}"
        )
