"""
Spectral Matching and Identification Engine
Multi-algorithm correlation with confidence scoring
"""

import numpy as np
from typing import List, Dict, Tuple
import json
from pathlib import Path


class SpectrumMatcher:
    """Spectral identification and matching engine"""

    @staticmethod
    def pearson_correlation(y1: np.ndarray, y2: np.ndarray) -> float:
        """
        Calculate Pearson correlation coefficient

        Args:
            y1: First spectrum intensities
            y2: Second spectrum intensities

        Returns:
            Correlation coefficient (0-1)
        """
        if len(y1) != len(y2):
            raise ValueError("Spectra must have same length")

        correlation_matrix = np.corrcoef(y1, y2)
        return float(correlation_matrix[0, 1])

    @staticmethod
    def cosine_similarity(y1: np.ndarray, y2: np.ndarray) -> float:
        """
        Calculate cosine similarity

        Args:
            y1: First spectrum intensities
            y2: Second spectrum intensities

        Returns:
            Cosine similarity (0-1)
        """
        dot_product = np.dot(y1, y2)
        norm1 = np.linalg.norm(y1)
        norm2 = np.linalg.norm(y2)

        if norm1 == 0 or norm2 == 0:
            return 0.0

        return float(dot_product / (norm1 * norm2))

    @staticmethod
    def euclidean_similarity(y1: np.ndarray, y2: np.ndarray) -> float:
        """
        Calculate normalized Euclidean similarity

        Args:
            y1: First spectrum intensities
            y2: Second spectrum intensities

        Returns:
            Similarity score (0-1)
        """
        distance = np.linalg.norm(y1 - y2)
        max_distance = np.sqrt(len(y1) * 2)  # Maximum possible distance

        return float(1 - (distance / max_distance))

    @staticmethod
    def spectral_angle(y1: np.ndarray, y2: np.ndarray) -> float:
        """
        Calculate Spectral Angle Mapper (SAM) similarity

        Args:
            y1: First spectrum intensities
            y2: Second spectrum intensities

        Returns:
            SAM similarity (0-1)
        """
        cosine_sim = SpectrumMatcher.cosine_similarity(y1, y2)
        angle = np.arccos(np.clip(cosine_sim, -1, 1))

        # Convert angle to similarity (0 = identical, π/2 = orthogonal)
        return float(1 - (2 * angle / np.pi))

    @staticmethod
    def get_confidence_level(score: float) -> str:
        """
        Convert similarity score to confidence level

        Args:
            score: Similarity score (0-1 or 0-100)

        Returns:
            Confidence level string
        """
        if score > 1:
            score = score / 100

        if score >= 0.95:
            return "Excellent"
        elif score >= 0.85:
            return "Very Good"
        elif score >= 0.75:
            return "Good"
        elif score >= 0.60:
            return "Fair"
        else:
            return "Poor"

    @staticmethod
    def match_against_library(
        unknown_y: np.ndarray,
        library_data: List[Dict],
        method: str = "pearson",
        top_n: int = 5,
    ) -> List[Dict]:
        """
        Match unknown spectrum against reference library

        Args:
            unknown_y: Unknown spectrum intensities
            library_data: List of reference spectra with metadata
            method: Matching method ('pearson', 'cosine', 'euclidean', 'sam')
            top_n: Number of top matches to return

        Returns:
            List of top matches with scores and metadata
        """
        results = []

        for ref_entry in library_data:
            ref_y = np.array(ref_entry["intensities"])

            # Calculate similarity
            if method == "pearson":
                score = SpectrumMatcher.pearson_correlation(unknown_y, ref_y)
            elif method == "cosine":
                score = SpectrumMatcher.cosine_similarity(unknown_y, ref_y)
            elif method == "euclidean":
                score = SpectrumMatcher.euclidean_similarity(unknown_y, ref_y)
            elif method == "sam":
                score = SpectrumMatcher.spectral_angle(unknown_y, ref_y)
            else:
                score = SpectrumMatcher.pearson_correlation(unknown_y, ref_y)

            results.append(
                {
                    "polymer": ref_entry.get("polymer", "Unknown"),
                    "library_id": ref_entry.get("id", "N/A"),
                    "match_score": score * 100,
                    "confidence": SpectrumMatcher.get_confidence_level(score),
                    "technique": ref_entry.get("technique", "FTIR"),
                    "metadata": ref_entry.get("metadata", {}),
                }
            )

        # Sort by score and return top N
        results.sort(key=lambda x: x["match_score"], reverse=True)

        # Add rank
        for i, result in enumerate(results[:top_n], 1):
            result["rank"] = i

        return results[:top_n]
