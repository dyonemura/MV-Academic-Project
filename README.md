# The Influence of Macroeconomic Indicators on Money Velocity (Group 112, FA23)

Project notebook: [FinalProject_Group112_FA23.ipynb](https://github.com/dyonemura/MV-Academic-Project/blob/master/FinalProject_Group112_FA23.ipynb)

Short Description
- Objective: Quantify which macroeconomic indicators (interest rate, corporate profits, S&P 500 change, Economic Policy Uncertainty, Gini coefficient, party control) most influence M2 money velocity in the U.S. (2000–2020).
- Approach: EDA, time-series cleaning and alignment, block bootstrap to handle autocorrelation, and heteroskedasticity-robust OLS regression.

Key findings (summary)
- Economic Policy Uncertainty (EPU) is the strongest statistically significant predictor of lower money velocity.
- Change in S&P 500, change in interest rate, and US Gini coefficient also show significant associations.
- Unemployment rate was dropped because it did not show a suitable linear relationship with M2V.

Important Functions and Objects
- [`block_bootstrap`] - Custom function used for block resampling of time-series data to prevent autocorrelation.
- [`finance_df_updated_final`] - Final processed dataset used for modeling and visualization.

How to reproduce
1. Requirements
   - Python 3.8+
   - Packages: pandas, numpy, seaborn, matplotlib, scikit-learn, statsmodels, scipy
2. Place the notebook and the CSV data files used by the notebook (e.g., `M2V.csv`, `FEDFUNDS.csv`, `unemployment_rate.csv`, `corporate_profits_after_tax.csv`, `US_Policy_Uncertainty_Data.csv`, `S&P500.csv`, `gini_coefficient.csv`, `1-20.csv`) in the same working directory as the notebook.
3. Open and run the notebook: open [FinalProject_Group112_FA23.ipynb](c:\Users\dyone\Downloads\FinalProject_Group112_FA23.ipynb) in Jupyter or VS Code and run cells top-to-bottom.

Reproducible commands (example)
```bash
# Create a virtual environment (optional)
python -m venv venv

# Activate the environment
# macOS / Linux
source venv/bin/activate

# Windows
venv\Scripts\activate

# Install dependencies
pip install pandas numpy seaborn matplotlib scikit-learn statsmodels scipy
