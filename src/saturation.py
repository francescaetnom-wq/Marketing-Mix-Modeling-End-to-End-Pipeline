"""Saturation transformation functions (diminishing returns)."""

import numpy as np


def hill_saturation(x: np.ndarray, alpha: float, gamma: float) -> np.ndarray:
    """Apply a Hill saturation curve to a spend signal already transformed with adstock."""
    x = np.asarray(x, dtype=float)
    x_norm = x / (x.max() if x.max() > 0 else 1)
    return x_norm**alpha / (x_norm**alpha + gamma**alpha)
