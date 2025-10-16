"""
Spectrum data models
"""

from pydantic import BaseModel, Field, ConfigDict
from typing import List, Optional, Dict
from datetime import datetime


class SpectrumData(BaseModel):
    """Spectrum data structure"""

    wavenumbers: List[float] = Field(..., description="Wavenumber/2theta values")
    intensities: List[float] = Field(..., description="Intensity values")
    metadata: Optional[Dict] = Field(default={}, description="Additional metadata")

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "wavenumbers": [400, 401, 402],
                "intensities": [0.1, 0.2, 0.15],
                "metadata": {"technique": "FTIR", "sample_id": "S001"},
            }
        }
    )


class SpectrumFile(BaseModel):
    """Uploaded spectrum file information"""

    filename: str = Field(..., description="Original filename")
    file_path: str = Field(..., description="Saved file path")
    upload_time: datetime = Field(default_factory=datetime.now)
    file_size: int = Field(..., description="File size in bytes")
    file_type: str = Field(..., description="File extension")

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "filename": "sample_001.csv",
                "file_path": "/uploads/sample_001.csv",
                "upload_time": "2025-10-16T17:30:00",
                "file_size": 12345,
                "file_type": "csv",
            }
        }
    )


class ProcessingParams(BaseModel):
    """Spectral processing parameters"""

    baseline_correction: bool = Field(
        default=True, description="Apply baseline correction"
    )
    smoothing: bool = Field(default=True, description="Apply Savitzky-Golay smoothing")
    normalization: str = Field(default="minmax", description="Normalization method")
    derivative_order: int = Field(
        default=0, ge=0, le=2, description="Derivative order (0, 1, or 2)"
    )
    remove_spikes: bool = Field(default=False, description="Remove cosmic ray spikes")

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "baseline_correction": True,
                "smoothing": True,
                "normalization": "minmax",
                "derivative_order": 1,
                "remove_spikes": False,
            }
        }
    )
