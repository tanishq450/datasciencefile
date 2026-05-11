import numpy as np
import pandas as pd
from scipy.stats import skew, kurtosis

np.random.seed(0)
rand_vals = np.random.randn(1000)

df = pd.DataFrame({"value": rand_vals})

# Compute statistics
pandas_skew = df["value"].skew()
pandas_kurt = df["value"].kurt()
scipy_skew = skew(rand_vals)
scipy_kurt = kurtosis(rand_vals)

# Print results to console
print("--- Skewness & Kurtosis (Random Data) ---")
print(f"Pandas  skewness : {pandas_skew:.5f}")
print(f"Pandas  kurtosis : {pandas_kurt:.5f}")
print(f"Scipy   skewness : {scipy_skew:.5f}")
print(f"Scipy   kurtosis : {scipy_kurt:.5f}")