"""
Analysis result models
"""

from pydantic import BaseModel, Field, ConfigDict
from typing import List, Optional, Dict
from datetime import datetime


class MatchResult(BaseModel):
    """Single match result"""

    rank: int = Field(..., description="Match ranking")
    polymer: str = Field(..., description="Identified polymer name")
    library_id: str = Field(..., description="Library reference ID")
    match_score: float = Field(..., ge=0, le=100, description="Match score percentage")
    confidence: str = Field(..., description="Confidence level")
    technique: str = Field(..., description="Analysis technique")
    metadata: Optional[Dict] = Field(default={}, description="Additional metadata")

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "rank": 1,
                "polymer": "HDPE",
                "library_id": "HDPE_FTIR_001",
                "match_score": 96.5,
                "confidence": "Excellent",
                "technique": "FTIR",
                "metadata": {"grade": "injection_molding"},
            }
        }
    )


class AnalysisResult(BaseModel):
    """Complete analysis result"""

    analysis_id: str = Field(..., description="Unique analysis ID")
    sample_name: str = Field(..., description="Sample name")
    timestamp: datetime = Field(default_factory=datetime.now)
    technique: str = Field(..., description="Analysis technique (FTIR/XRD)")
    matches: List[MatchResult] = Field(..., description="Top matches")
    processing_params: Dict = Field(..., description="Processing parameters used")
    spectrum_data: Optional[Dict] = Field(
        default=None, description="Processed spectrum data"
    )

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "analysis_id": "AN-2025-001",
                "sample_name": "Unknown_Sample_001",
                "timestamp": "2025-10-16T17:30:00",
                "technique": "FTIR",
                "matches": [],
                "processing_params": {},
                "spectrum_data": None,
            }
        }
    )


class BatchAnalysisRequest(BaseModel):
    """Batch analysis request"""

    file_paths: List[str] = Field(..., description="List of file paths to analyze")
    processing_params: Dict = Field(..., description="Processing parameters")
    database_name: str = Field(..., description="Reference database to use")

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "file_paths": ["/uploads/sample1.csv", "/uploads/sample2.csv"],
                "processing_params": {"baseline_correction": True},
                "database_name": "polymer_library.json",
            }
        }
    )
