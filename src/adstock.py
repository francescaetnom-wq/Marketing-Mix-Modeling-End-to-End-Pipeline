"""Adstock transformation functions (delayed effect of advertising)."""

import numpy as np


def geometric_adstock(x: np.ndarray, theta: float) -> np.ndarray:
    """Apply geometric adstock: each period inherits a theta share of the previous spend."""
    x = np.asarray(x, dtype=float)
    adstocked = np.zeros_like(x)
    adstocked[0] = x[0]
    for t in range(1, len(x)):
        adstocked[t] = x[t] + theta * adstocked[t - 1]
    return adstocked
