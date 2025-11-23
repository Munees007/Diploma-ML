import pandas as pd
import matplotlib.pyplot as plt
data = pd.read_csv("F:\Diploma ML\DataSets\Heirarchy.csv")

from scipy.cluster.hierarchy import dendrogram, linkage

res = linkage(data,method='complete',metric='euclidean')

print(res)

dendrogram(res)

plt.show()