
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

df = pd.read_csv("Mall_Customers.csv")

X = df.drop("CustomerID", axis=1)

X = pd.get_dummies(X, drop_first=True)

kmeans1 = KMeans(n_clusters=5, random_state=42, n_init=10)
df["Cluster_Without_Scaling"] = kmeans1.fit_predict(X)

scaler = StandardScaler()

X_scaled = X.copy()

cols = [col for col in X.columns if col != "Age"]

X_scaled[cols] = scaler.fit_transform(X[cols])

kmeans2 = KMeans(n_clusters=5, random_state=42, n_init=10)
df["Cluster_With_Scaling"] = kmeans2.fit_predict(X_scaled)

print(df)

print("\nWithout Scaling:")
print(df["Cluster_Without_Scaling"].value_counts())

print("\nWith Scaling:")
print(df["Cluster_With_Scaling"].value_counts())
