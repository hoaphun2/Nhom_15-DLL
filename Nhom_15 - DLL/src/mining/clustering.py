from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
from sklearn.preprocessing import StandardScaler
import matplotlib.pyplot as plt
import seaborn as sns

class ClusterMiner:
    def __init__(self, random_state=42):
        self.random_state = random_state
        self.scaler = StandardScaler()
        
    def find_optimal_k(self, X, k_range=range(2, 6)):
        X_scaled = self.scaler.fit_transform(X)
        inertias = []
        sil_scores = []
        
        for k in k_range:
            kmeans = KMeans(n_clusters=k, random_state=self.random_state)
            kmeans.fit(X_scaled)
            inertias.append(kmeans.inertia_)
            sil_scores.append(silhouette_score(X_scaled, kmeans.labels_))
            
        return inertias, sil_scores
        
    def fit_predict(self, X, n_clusters):
        X_scaled = self.scaler.fit_transform(X)
        kmeans = KMeans(n_clusters=n_clusters, random_state=self.random_state)
        return kmeans.fit_predict(X_scaled)
