# Marketing Mix Modeling — End-to-End Pipeline

From raw weekly spend data to a budget optimizer, with results surfaced in an interactive Power BI dashboard.

## What is Marketing Mix Modeling?

Marketing Mix Modeling (MMM) is a statistical technique that decomposes historical sales (or revenue) into the contribution of each marketing channel — TV, search, social, print, out-of-home — plus a baseline that captures organic demand. It works by regressing revenue on transformed media signals and control variables, estimating how much incremental revenue each channel actually drives. Because it relies on aggregate, historical spend and revenue data rather than user-level tracking or cookies, MMM is inherently privacy-safe and resilient to the loss of third-party tracking. Marketers use these channel-level contributions and the resulting ROI estimates to decide how to reallocate budget for maximum return.

## Dashboard

![Model Overview](assets/model_overview.png)
*Model fit (R² = 0.91) and predicted vs. actual revenue over time.*

![Channel Insights](assets/channel_insights.png)
*Estimated contribution and proxy ROI for each marketing channel.*

![Budget Optimization](assets/budget_optimization.png)
*Current vs. optimized budget allocation and projected revenue uplift.*

## Methodology

1. **ETL** — load Robyn's simulated weekly dataset (`data/dt_simulated_weekly.csv`), parse the date column, and clean the `events` field, which encodes "no event" as the literal string `"na"` rather than a true null.
2. **Transformations** — apply **geometric adstock** to each channel first, to model the carryover effect of advertising (this week's exposure inherits a decayed share of last week's), then apply **Hill saturation** to the adstocked signal, to model diminishing returns. The order matters: adstock must run first because saturation is a non-linear, level-dependent transform — saturating raw spend before accounting for carryover would systematically understate the contribution of channels with a strong carryover effect.
3. **Modeling** — fit an OLS regression of `revenue ~ transformed_channels + controls` (competitor sales, special events) using `statsmodels`, achieving **R² = 0.91**.
4. **Optimization** — use `scipy.optimize.minimize` (SLSQP) to find the budget split across channels that maximizes predicted revenue under a fixed total budget constraint, yielding a projected **+24.4% revenue uplift**.

## Tech Stack

- **Python** — pandas, numpy, statsmodels, scipy
- **Power BI** — dashboard and reporting

## Project Structure

```
mmm_project/
├── assets/                          # dashboard screenshots
│   ├── model_overview.png
│   ├── channel_insights.png
│   └── budget_optimization.png
├── data/
│   ├── dt_simulated_weekly.csv      # raw input dataset (Robyn weekly demo data)
│   ├── dt_transformed.csv           # dataset with adstock + saturation columns added
│   ├── coefficients.csv             # OLS coefficients, p-values and proxy ROI per channel
│   ├── optimized_budget.csv         # current vs. optimized budget allocation
│   └── powerbi/                     # data exports feeding the Power BI dashboard
├── notebooks/
│   ├── 01_exploration.ipynb         # exploratory data analysis (EDA)
│   ├── 02_transformations.ipynb     # adstock + saturation transformations
│   ├── 03_model.ipynb               # OLS regression model
│   └── 04_optimizer.ipynb           # budget optimizer
├── src/
│   ├── adstock.py                   # geometric adstock transformation
│   ├── saturation.py                # Hill saturation transformation
│   ├── model.py                     # OLS regression wrapper
│   └── optimizer.py                 # budget allocation logic
└── requirements.txt
```

## Key Results

- **Model fit**: R² = **0.91**
- **Proxy ROI per channel** (revenue per € spent, based on each channel's typical contribution):

  | Channel | Proxy ROI (revenue per € spent) |
  |---|---|
  | TV | 0.041 |
  | Search | 0.023 |
  | Facebook | 0.019 |
  | Print | 0.016 |
  | Out of Home | 0.010 |

- **Budget optimization**: reallocating the same total weekly budget toward higher-return channels yields a projected **+24.4% revenue uplift** with no increase in total spend.

## Limitations & Future Work

- **OLS is a simplification**: it produces point estimates with no uncertainty quantification, and assumes a linear relationship once transformations are applied.
- **Fixed hyperparameters**: adstock decay and Hill saturation parameters are hand-set rather than estimated from the data.
- **No uncertainty quantification**: contributions, ROI, and the optimized allocation are single-point estimates, with no credible intervals.
- **Next step**: migrate to a Bayesian MMM (e.g. with `PyMC` / `pymc-marketing`), which would provide priors, credible intervals on channel contributions, and uncertainty-aware optimization.

## How to Run

```bash
# 1. Create and activate a virtual environment
python3 -m venv venv
source venv/bin/activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the notebooks in order
jupyter lab notebooks/
# 01_exploration.ipynb -> 02_transformations.ipynb -> 03_model.ipynb -> 04_optimizer.ipynb
```
