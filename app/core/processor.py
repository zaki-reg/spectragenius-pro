"""
Advanced Spectral Processing Engine
Baseline correction, smoothing, normalization, derivatives
"""

import numpy as np
from scipy import sparse, signal
from scipy.interpolate import interp1d
from scipy.signal import savgol_filter
from scipy.sparse.linalg import spsolve
from typing import Tuple, Optional
import warnings

warnings.filterwarnings("ignore")


class SpectrumProcessor:
    """Advanced spectral processing algorithms"""

    @staticmethod
    def baseline_als(
        y: np.ndarray, lam: float = 1e5, p: float = 0.01, niter: int = 10
    ) -> np.ndarray:
        """
        Asymmetric Least Squares baseline correction

        Args:
            y: Intensity values
            lam: Smoothness parameter (larger = smoother baseline)
            p: Asymmetry parameter (smaller = more baseline)
            niter: Number of iterations

        Returns:
            Baseline-corrected spectrum
        """
        L = len(y)
        D = sparse.diags([1, -2, 1], [0, -1, -2], shape=(L, L - 2))
        w = np.ones(L)

        for i in range(niter):
            W = sparse.spdiags(w, 0, L, L)
            Z = W + lam * D.dot(D.transpose())
            z = spsolve(Z, w * y)
            w = p * (y > z) + (1 - p) * (y < z)

        return y - z

    @staticmethod
    def smooth_savgol(
        y: np.ndarray, window_length: int = 11, polyorder: int = 3
    ) -> np.ndarray:
        """
        Savitzky-Golay smoothing filter

        Args:
            y: Intensity values
            window_length: Filter window size (must be odd)
            polyorder: Polynomial order

        Returns:
            Smoothed spectrum
        """
        if window_length % 2 == 0:
            window_length += 1

        if window_length < polyorder + 2:
            window_length = polyorder + 2
            if window_length % 2 == 0:
                window_length += 1

        return savgol_filter(y, window_length, polyorder)

    @staticmethod
    def normalize(y: np.ndarray, method: str = "minmax") -> np.ndarray:
        """
        Normalize spectrum intensities

        Args:
            y: Intensity values
            method: 'minmax', 'vector', 'area', or 'peak'

        Returns:
            Normalized spectrum
        """
        if method == "minmax":
            y_min, y_max = y.min(), y.max()
            if y_max - y_min == 0:
                return y
            return (y - y_min) / (y_max - y_min)

        elif method == "vector":
            norm = np.linalg.norm(y)
            if norm == 0:
                return y
            return y / norm

        elif method == "area":
            area = np.trapz(np.abs(y))
            if area == 0:
                return y
            return y / area

        elif method == "peak":
            peak = np.max(np.abs(y))
            if peak == 0:
                return y
            return y / peak

        return y

    @staticmethod
    def derivative(x: np.ndarray, y: np.ndarray, order: int = 1) -> np.ndarray:
        """
        Calculate derivative spectrum

        Args:
            x: Wavenumber values
            y: Intensity values
            order: Derivative order (1 or 2)

        Returns:
            Derivative spectrum
        """
        deriv = np.gradient(y, x, edge_order=2)

        if order == 2:
            deriv = np.gradient(deriv, x, edge_order=2)

        return deriv

    @staticmethod
    def interpolate(
        x_old: np.ndarray, y_old: np.ndarray, x_new: np.ndarray
    ) -> np.ndarray:
        """
        Interpolate spectrum to new wavenumber range

        Args:
            x_old: Original wavenumbers
            y_old: Original intensities
            x_new: Target wavenumbers

        Returns:
            Interpolated intensities
        """
        f = interp1d(
            x_old, y_old, kind="cubic", fill_value="extrapolate", bounds_error=False
        )
        return f(x_new)

    @staticmethod
    def remove_spikes(y: np.ndarray, threshold: float = 3.0) -> np.ndarray:
        """
        Remove cosmic ray spikes using median filtering

        Args:
            y: Intensity values
            threshold: Spike detection threshold (std deviations)

        Returns:
            Spike-corrected spectrum
        """
        y_median = signal.medfilt(y, kernel_size=5)
        diff = np.abs(y - y_median)
        std = np.std(diff)

        spikes = diff > threshold * std
        y_corrected = y.copy()
        y_corrected[spikes] = y_median[spikes]

        return y_corrected

    @staticmethod
    def full_pipeline(
        x: np.ndarray,
        y: np.ndarray,
        baseline: bool = True,
        smooth: bool = True,
        normalize_method: str = "minmax",
        derivative_order: int = 0,
        remove_spikes_flag: bool = False,
        target_x: Optional[np.ndarray] = None,
    ) -> Tuple[np.ndarray, np.ndarray]:
        """
        Complete preprocessing pipeline

        Args:
            x: Wavenumber values
            y: Intensity values
            baseline: Apply baseline correction
            smooth: Apply smoothing
            normalize_method: Normalization method
            derivative_order: Derivative order (0, 1, or 2)
            remove_spikes_flag: Remove spikes
            target_x: Target wavenumber range for interpolation

        Returns:
            Processed (x, y) tuple
        """
        y_processed = y.copy()

        # Remove spikes
        if remove_spikes_flag:
            y_processed = SpectrumProcessor.remove_spikes(y_processed)

        # Baseline correction
        if baseline:
            y_processed = SpectrumProcessor.baseline_als(y_processed)

        # Smoothing
        if smooth:
            y_processed = SpectrumProcessor.smooth_savgol(y_processed)

        # Interpolation to target range
        x_processed = x
        if target_x is not None:
            y_processed = SpectrumProcessor.interpolate(x, y_processed, target_x)
            x_processed = target_x

        # Derivative
        if derivative_order > 0:
            y_processed = SpectrumProcessor.derivative(
                x_processed, y_processed, derivative_order
            )

        # Normalization
        if normalize_method:
            y_processed = SpectrumProcessor.normalize(y_processed, normalize_method)

        return x_processed, y_processed
