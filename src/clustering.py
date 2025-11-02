# src/clustering.py
import pandas as pd
from sklearn.cluster import KMeans
import matplotlib.pyplot as plt

def cluster_orders(orders_csv, k=3):
    df = pd.read_csv(orders_csv)
    coords = df[['lat','lon']].values
    kmeans = KMeans(n_clusters=k, random_state=0).fit(coords)
    df['cluster'] = kmeans.labels_
    return df, kmeans

def plot_clusters(df, kmeans, out_path):
    plt.figure(figsize=(6,6))
    for c in df['cluster'].unique():
        sub = df[df['cluster']==c]
        plt.scatter(sub['lon'], sub['lat'])
    centers = kmeans.cluster_centers_
    plt.scatter(centers[:,1], centers[:,0], marker='X', s=100)
    plt.xlabel('lon'); plt.ylabel('lat')
    plt.title('Clusters de Entregas')
    plt.savefig(out_path, dpi=150)
