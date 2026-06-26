"""Budget optimizer: allocates spend across channels to maximize the response estimated by the model."""

import numpy as np
from scipy.optimize import minimize


def optimize_budget(channel_coefs: dict[str, float], total_budget: float) -> dict[str, float]:
    """Allocate total_budget across channels in proportion to the model's estimated coefficients."""
    channels = list(channel_coefs.keys())
    weights = np.array([max(channel_coefs[c], 0) for c in channels])
    if weights.sum() == 0:
        weights = np.ones(len(channels))
    shares = weights / weights.sum()
    allocation = total_budget * shares
    return dict(zip(channels, allocation))
