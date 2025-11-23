import pandas as pd
import numpy as np
from apriori_python import apriori

data = pd.read_csv("F:\Diploma ML\DataSets\Apriori.csv")

arr = np.array(data)

frequentItem, rules = apriori(arr,minSup=0.25,minConf=0.25)

print(f"FrequentItems = {frequentItem}")

print(f"Rules = {rules}")