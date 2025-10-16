"""
Unit tests for spectral matching module
"""

import pytest
import numpy as np
from app.core.matcher import SpectrumMatcher


class TestSpectrumMatcher:
    """Test SpectrumMatcher class"""

    @pytest.fixture
    def sample_spectra(self):
        """Create sample spectra for testing"""
        y1 = np.sin(np.linspace(0, 10, 100))
        y2 = np.sin(np.linspace(0, 10, 100)) + 0.1 * np.random.randn(100)
        y3 = np.cos(np.linspace(0, 10, 100))
        return y1, y2, y3

    def test_pearson_correlation_identical(self):
        """Test Pearson correlation with identical spectra"""
        y = np.random.randn(100)
        score = SpectrumMatcher.pearson_correlation(y, y)
        assert np.isclose(score, 1.0, atol=1e-6)

    def test_pearson_correlation_similar(self, sample_spectra):
        """Test Pearson correlation with similar spectra"""
        y1, y2, y3 = sample_spectra
        score = SpectrumMatcher.pearson_correlation(y1, y2)
        assert score > 0.8  # Should be highly correlated

    def test_pearson_correlation_different(self, sample_spectra):
        """Test Pearson correlation with different spectra"""
        y1, y2, y3 = sample_spectra
        score = SpectrumMatcher.pearson_correlation(y1, y3)
        assert score < 0.5  # Should be lowly correlated

    def test_cosine_similarity_identical(self):
        """Test cosine similarity with identical spectra"""
        y = np.random.randn(100)
        score = SpectrumMatcher.cosine_similarity(y, y)
        assert np.isclose(score, 1.0, atol=1e-6)

    def test_cosine_similarity(self, sample_spectra):
        """Test cosine similarity"""
        y1, y2, y3 = sample_spectra
        score = SpectrumMatcher.cosine_similarity(y1, y2)
        assert 0 <= score <= 1

    def test_euclidean_similarity(self, sample_spectra):
        """Test Euclidean similarity"""
        y1, y2, y3 = sample_spectra
        score = SpectrumMatcher.euclidean_similarity(y1, y2)
        assert 0 <= score <= 1

    def test_spectral_angle(self, sample_spectra):
        """Test Spectral Angle Mapper"""
        y1, y2, y3 = sample_spectra
        score = SpectrumMatcher.spectral_angle(y1, y2)
        assert 0 <= score <= 1

    def test_get_confidence_level(self):
        """Test confidence level assignment"""
        assert SpectrumMatcher.get_confidence_level(0.96) == "Excellent"
        assert SpectrumMatcher.get_confidence_level(0.88) == "Very Good"
        assert SpectrumMatcher.get_confidence_level(0.78) == "Good"
        assert SpectrumMatcher.get_confidence_level(0.65) == "Fair"
        assert SpectrumMatcher.get_confidence_level(0.50) == "Poor"

    def test_get_confidence_level_percentage(self):
        """Test confidence level with percentage input"""
        assert SpectrumMatcher.get_confidence_level(96.0) == "Excellent"
        assert SpectrumMatcher.get_confidence_level(88.0) == "Very Good"

    def test_match_against_library(self, sample_spectra):
        """Test matching against reference library"""
        y1, y2, y3 = sample_spectra

        library = [
            {
                "id": "REF_001",
                "polymer": "HDPE",
                "technique": "FTIR",
                "intensities": y1.tolist(),
                "metadata": {"grade": "A"},
            },
            {
                "id": "REF_002",
                "polymer": "PET",
                "technique": "FTIR",
                "intensities": y3.tolist(),
                "metadata": {"grade": "B"},
            },
        ]

        results = SpectrumMatcher.match_against_library(
            y2, library, method="pearson", top_n=2
        )

        assert len(results) == 2
        assert results[0]["rank"] == 1
        assert "polymer" in results[0]
        assert "match_score" in results[0]
        assert "confidence" in results[0]
        assert results[0]["match_score"] >= results[1]["match_score"]

    def test_match_different_methods(self, sample_spectra):
        """Test matching with different methods"""
        y1, y2, y3 = sample_spectra

        library = [
            {
                "id": "REF_001",
                "polymer": "HDPE",
                "technique": "FTIR",
                "intensities": y1.tolist(),
            }
        ]

        methods = ["pearson", "cosine", "euclidean", "sam"]

        for method in methods:
            results = SpectrumMatcher.match_against_library(
                y2, library, method=method, top_n=1
            )
            assert len(results) == 1
            assert 0 <= results[0]["match_score"] <= 100


class TestMatcherEdgeCases:
    """Test edge cases"""

    def test_different_length_spectra(self):
        """Test error handling for different length spectra"""
        y1 = np.random.randn(100)
        y2 = np.random.randn(50)

        with pytest.raises(ValueError):
            SpectrumMatcher.pearson_correlation(y1, y2)

    def test_zero_spectra(self):
        """Test handling of zero spectra"""
        y1 = np.zeros(100)
        y2 = np.ones(100)

        score = SpectrumMatcher.cosine_similarity(y1, y2)
        assert score == 0.0


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
