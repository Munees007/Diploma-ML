import pandas as pd
import numpy as np
data = pd.read_csv("F:\Diploma ML\DataSets\Kmeans.csv",header=None)

from sklearn.cluster import KMeans

arr = np.array(data)
cluster = KMeans(n_clusters=2).fit(arr.reshape(-1,1))

print(f"Centers = {cluster.cluster_centers_}")
cluster.predict(arr.reshape(-1,1))
print(f"Labels = {cluster.labels_}")


for i in range(0,len(arr)):
    print(f"Data : {arr[i]} => cluster type {cluster.predict(arr[i].reshape(-1,1))}")