import pandas as pd
import numpy as np
data = pd.read_csv("F:\Diploma ML\DataSets\Statistics.csv",header=None)

arr = np.array([data])

print(f"Mean = {np.mean(arr)}")
print(f"Median = {np.median(arr)}")
print(f"Standard Deviation = {np.std(arr)}")
print(f"Variance = {np.var(arr)}")
