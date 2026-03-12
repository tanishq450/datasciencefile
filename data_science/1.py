import pandas as pd
import numpy as np



# From dictionary
data_dict = {'a': 10, 'b': 20, 'c': 30}
series_dict = pd.Series(data_dict)
print(series_dict)

# From array
arr = np.array([5, 15, 25, 35])
series_arr = pd.Series(arr)
print(series_arr)