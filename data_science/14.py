import numpy as np
import pandas as pd

data = pd.Series(np.random.randn(20))

print(data.skew())