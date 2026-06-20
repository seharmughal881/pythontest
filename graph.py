import numpy as np
import matplotlib.pyplot as plt
from sklearn.cluster import DBSCAN
from sklearn.datasets import make_moons

# 🔹 Generate complex real-world shaped data
X, _ = make_moons(n_samples=300, noise=0.08)

# 🔹 DBSCAN model
dbscan = DBSCAN(eps=0.2, min_samples=5)
labels = dbscan.fit_predict(X)

# 🔹 Plot result
plt.scatter(X[:,0], X[:,1], c=labels, cmap='plasma', s=50)
# plt.scatter(x-axis, y-axis, color, color-style, size)
plt.title("🌍 DBSCAN: Real-World Density Clustering (Industry Level)")
plt.xlabel("Longitude-like Feature")
plt.ylabel("Latitude-like Feature")
plt.show()