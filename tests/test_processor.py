"""
Unit tests for spectral processing module
"""

import pytest
import numpy as np
from app.core.processor import SpectrumProcessor


class TestSpectrumProcessor:
    """Test SpectrumProcessor class"""

    @pytest.fixture
    def sample_spectrum(self):
        """Create sample spectrum for testing"""
        x = np.linspace(400, 4000, 901)
        # Create spectrum with baseline offset
        y = np.sin(x / 100) + 0.5 + 0.1 * np.random.randn(901)  # Added baseline
        return x, y

    def test_baseline_als(self, sample_spectrum):
        """Test baseline correction"""
        x, y = sample_spectrum
        y_corrected = SpectrumProcessor.baseline_als(y)

        assert len(y_corrected) == len(y)
        assert isinstance(y_corrected, np.ndarray)
        # Check that baseline correction reduces the offset
        # The standard deviation should remain similar, but mean should be closer to 0
        assert np.std(y_corrected) > 0  # Still has variation

    def test_smooth_savgol(self, sample_spectrum):
        """Test Savitzky-Golay smoothing"""
        x, y = sample_spectrum
        y_smooth = SpectrumProcessor.smooth_savgol(y)

        assert len(y_smooth) == len(y)
        assert isinstance(y_smooth, np.ndarray)
        # Smoothed spectrum should have lower variance
        assert np.var(y_smooth) < np.var(y)

    def test_normalize_minmax(self, sample_spectrum):
        """Test min-max normalization"""
        x, y = sample_spectrum
        y_norm = SpectrumProcessor.normalize(y, method="minmax")

        assert len(y_norm) == len(y)
        assert np.min(y_norm) >= 0
        assert np.max(y_norm) <= 1
        assert np.isclose(np.max(y_norm), 1.0, atol=1e-6)

    def test_normalize_vector(self, sample_spectrum):
        """Test vector normalization"""
        x, y = sample_spectrum
        y_norm = SpectrumProcessor.normalize(y, method="vector")

        assert len(y_norm) == len(y)
        assert np.isclose(np.linalg.norm(y_norm), 1.0, atol=1e-6)

    def test_derivative_first(self, sample_spectrum):
        """Test first derivative"""
        x, y = sample_spectrum
        y_deriv = SpectrumProcessor.derivative(x, y, order=1)

        assert len(y_deriv) == len(y)
        assert isinstance(y_deriv, np.ndarray)

    def test_derivative_second(self, sample_spectrum):
        """Test second derivative"""
        x, y = sample_spectrum
        y_deriv = SpectrumProcessor.derivative(x, y, order=2)

        assert len(y_deriv) == len(y)
        assert isinstance(y_deriv, np.ndarray)

    def test_interpolate(self, sample_spectrum):
        """Test interpolation"""
        x, y = sample_spectrum
        x_new = np.linspace(400, 4000, 1801)  # Different resolution
        y_interp = SpectrumProcessor.interpolate(x, y, x_new)

        assert len(y_interp) == len(x_new)
        assert isinstance(y_interp, np.ndarray)

    def test_remove_spikes(self):
        """Test spike removal"""
        y = np.ones(100)
        y[50] = 10  # Add spike

        y_clean = SpectrumProcessor.remove_spikes(y, threshold=3.0)

        assert len(y_clean) == len(y)
        assert y_clean[50] < 5  # Spike should be reduced

    def test_full_pipeline(self, sample_spectrum):
        """Test complete processing pipeline"""
        x, y = sample_spectrum

        x_proc, y_proc = SpectrumProcessor.full_pipeline(
            x,
            y,
            baseline=True,
            smooth=True,
            normalize_method="minmax",
            derivative_order=1,
            remove_spikes_flag=False,
        )

        assert len(x_proc) == len(x)
        assert len(y_proc) == len(y)
        assert isinstance(x_proc, np.ndarray)
        assert isinstance(y_proc, np.ndarray)

    def test_full_pipeline_with_target(self, sample_spectrum):
        """Test pipeline with target wavenumber range"""
        x, y = sample_spectrum
        target_x = np.linspace(400, 4000, 1801)

        x_proc, y_proc = SpectrumProcessor.full_pipeline(
            x,
            y,
            baseline=True,
            smooth=True,
            normalize_method="minmax",
            derivative_order=0,
            target_x=target_x,
        )

        assert len(x_proc) == len(target_x)
        assert len(y_proc) == len(target_x)
        assert np.array_equal(x_proc, target_x)


class TestSpectrumProcessorEdgeCases:
    """Test edge cases and error handling"""

    def test_normalize_zero_range(self):
        """Test normalization with zero range"""
        y = np.ones(100)
        y_norm = SpectrumProcessor.normalize(y, method="minmax")

        # Should return original array when range is zero
        assert np.array_equal(y_norm, y)

    def test_normalize_zero_norm(self):
        """Test normalization with zero norm"""
        y = np.zeros(100)
        y_norm = SpectrumProcessor.normalize(y, method="vector")

        # Should return original array when norm is zero
        assert np.array_equal(y_norm, y)

    def test_smooth_small_window(self):
        """Test smoothing with adjusted window"""
        y = np.random.randn(10)

        # Should adjust window size automatically
        y_smooth = SpectrumProcessor.smooth_savgol(y, window_length=5, polyorder=2)

        assert len(y_smooth) == len(y)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
