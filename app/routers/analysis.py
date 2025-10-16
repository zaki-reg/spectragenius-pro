"""
Spectral analysis endpoints
"""

from fastapi import APIRouter, HTTPException
from fastapi.responses import JSONResponse
from pathlib import Path
from typing import Dict, List
import json
import numpy as np
import uuid
from datetime import datetime

from app.core.config import settings
from app.core.processor import SpectrumProcessor
from app.core.matcher import SpectrumMatcher
from app.models.spectrum import ProcessingParams, SpectrumData
from app.models.analysis import AnalysisResult, MatchResult

router = APIRouter()


def read_spectrum_file(file_path: str) -> tuple:
    """Read spectrum from CSV file"""
    try:
        data = np.loadtxt(file_path, delimiter=",", skiprows=1)
        wavenumbers = data[:, 0]
        intensities = data[:, 1]
        return wavenumbers, intensities
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Failed to read file: {str(e)}")


@router.post("/process")
async def process_spectrum(file_path: str, params: ProcessingParams):
    """
    Process a spectrum with specified parameters
    """
    if not Path(file_path).exists():
        raise HTTPException(status_code=404, detail="File not found")

    try:
        # Read spectrum
        x, y = read_spectrum_file(file_path)

        # Process
        x_proc, y_proc = SpectrumProcessor.full_pipeline(
            x,
            y,
            baseline=params.baseline_correction,
            smooth=params.smoothing,
            normalize_method=params.normalization,
            derivative_order=params.derivative_order,
            remove_spikes_flag=params.remove_spikes,
        )

        return {
            "status": "success",
            "processed_data": {
                "wavenumbers": x_proc.tolist(),
                "intensities": y_proc.tolist(),
            },
            "original_data": {"wavenumbers": x.tolist(), "intensities": y.tolist()},
            "params": params.dict(),
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Processing failed: {str(e)}")


@router.post("/identify", response_model=AnalysisResult)
async def identify_spectrum(
    file_path: str,
    database_name: str,
    params: ProcessingParams,
    sample_name: str = "Unknown",
    top_n: int = 5,
    method: str = "pearson",
):
    """
    Identify unknown spectrum against reference database
    """
    # Validate inputs
    if not Path(file_path).exists():
        raise HTTPException(status_code=404, detail="Spectrum file not found")

    db_path = Path(settings.DATABASE_DIR) / f"{database_name}.json"
    if not db_path.exists():
        raise HTTPException(status_code=404, detail="Database not found")

    try:
        # Read unknown spectrum
        x, y = read_spectrum_file(file_path)

        # Load database
        with db_path.open("r") as f:
            db_data = json.load(f)

        target_x = np.array(db_data["common_wavenumbers"])

        # Process unknown spectrum
        x_proc, y_proc = SpectrumProcessor.full_pipeline(
            x,
            y,
            baseline=params.baseline_correction,
            smooth=params.smoothing,
            normalize_method=params.normalization,
            derivative_order=params.derivative_order,
            remove_spikes_flag=params.remove_spikes,
            target_x=target_x,
        )

        # Match against library
        matches = SpectrumMatcher.match_against_library(
            y_proc, db_data["spectra"], method=method, top_n=top_n
        )

        # Create result
        analysis_id = (
            f"AN-{datetime.now().strftime('%Y%m%d')}-{uuid.uuid4().hex[:6].upper()}"
        )

        match_results = [MatchResult(**match) for match in matches]

        result = AnalysisResult(
            analysis_id=analysis_id,
            sample_name=sample_name,
            timestamp=datetime.now(),
            technique="FTIR",
            matches=match_results,
            processing_params=params.dict(),
            spectrum_data={
                "wavenumbers": x_proc.tolist(),
                "intensities": y_proc.tolist(),
            },
        )

        return result

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Identification failed: {str(e)}")


@router.post("/batch")
async def batch_identify(
    file_paths: List[str],
    database_name: str,
    params: ProcessingParams,
    top_n: int = 3,
    method: str = "pearson",
):
    """
    Batch identification of multiple samples
    """
    results = []
    errors = []

    for file_path in file_paths:
        try:
            sample_name = Path(file_path).stem
            result = await identify_spectrum(
                file_path=file_path,
                database_name=database_name,
                params=params,
                sample_name=sample_name,
                top_n=top_n,
                method=method,
            )
            results.append(result)
        except Exception as e:
            errors.append({"file": file_path, "error": str(e)})

    return {
        "processed": len(results),
        "failed": len(errors),
        "results": results,
        "errors": errors,
    }
