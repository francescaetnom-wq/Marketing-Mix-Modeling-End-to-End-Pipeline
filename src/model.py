"""Wrapper for the MMM regression model (OLS)."""

import pandas as pd
import statsmodels.api as sm


def fit_ols(df: pd.DataFrame, target: str, features: list[str]) -> sm.regression.linear_model.RegressionResultsWrapper:
    """Estimate an OLS model of target on the transformed features (adstock + saturation)."""
    X = sm.add_constant(df[features])
    y = df[target]
    return sm.OLS(y, X).fit()
