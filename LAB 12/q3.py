
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

df = pd.read_csv("students.csv")

X = df[['GPA', 'study_hours', 'attendance_rate']]

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

wcss = []

for k in range(2, 7):
    kmeans = KMeans(n_clusters=k, random_state=42, n_init=10)
    kmeans.fit(X_scaled)
    wcss.append(kmeans.inertia_)

plt.plot(range(2, 7), wcss, marker='o')
plt.title('Elbow Method')
plt.xlabel('Number of Clusters (K)')
plt.ylabel('WCSS')
plt.show()

optimal_k = 3

kmeans = KMeans(n_clusters=optimal_k, random_state=42, n_init=10)

df['Cluster'] = kmeans.fit_predict(X_scaled)

print("Student Clustering Results:")
print(df[['student_id', 'GPA', 'study_hours',
          'attendance_rate', 'Cluster']])

plt.figure(figsize=(8, 5))

plt.scatter(
    df['study_hours'],
    df['GPA'],
    c=df['Cluster'],
    cmap='viridis',
    s=100
)

plt.title('Student Segmentation Using K-Means')
plt.xlabel('Study Hours')
plt.ylabel('GPA')
plt.colorbar(label='Cluster')
plt.show()
