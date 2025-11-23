import pandas as pd
import numpy as np
data = pd.read_csv("F:\Diploma ML\DataSets\Flatten.csv",header=None)

arr = np.array([data])
print(f"Array:\n {arr}")
print(f"Flattern Matrix: {arr.flatten()}")
print(f"Flattern Matrix: {arr.flatten(order='F')}")

unique,frequency = np.unique(arr,return_counts=True)

print(f"Unique = {unique}")
print(f"Frequency = {frequency}")
