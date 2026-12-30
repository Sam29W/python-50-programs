"""
K-Means Clustering from Scratch

Implementation of K-means clustering algorithm with various initialization methods,
distance metrics, and evaluation metrics.
"""

import numpy as np
import matplotlib.pyplot as plt
from typing: List, Tuple, Optional, Dict
from dataclasses import dataclass
from abc import ABC, abstractmethod
import random
from sklearn.datasets import make_blobs


@dataclass
class KMeansResult:
    centroids: np.ndarray
    labels: np.ndarray
    inertia: float
    iterations: int
    converged: bool


class KMeans:
    """K-Means clustering with multiple initialization methods."""

    def __init__(self, n_clusters: int = 3, max_iter: int = 300,
                 tolerance: float = 1e-4, init_method: str = 'kmeans++',
                 random_state: int = None):
        self.n_clusters = n_clusters
        self.max_iter = max_iter
        self.tolerance = tolerance
        self.init_method = init_method
        self.random_state = random_state

        self.centroids = None
        self.labels = None
        self.inertia = None
        self.n_iter = 0
        self.converged = False

    def _initialize_centroids(self, X: np.ndarray) -> np.ndarray:
        """Initialize centroids using specified method."""
        n_samples, n_features = X.shape

        if self.init_method == 'random':
            indices = np.random.choice(n_samples, self.n_clusters, replace=False)
            return X[indices]

        elif self.init_method == 'kmeans++':
            centroids = np.zeros((self.n_clusters, n_features))
            # First centroid randomly
            centroids[0] = X[np.random.randint(n_samples)]

            for i in range(1, self.n_clusters):
                # Compute distances to nearest centroid
                distances = np.min([
                    np.sum((X - c) ** 2, axis=1) for c in centroids[:i]
                ], axis=0)
                # Choose next centroid with probability proportional to distance^2
                probs = distances / distances.sum()
                centroids[i] = X[np.random.choice(n_samples, p=probs)]

            return centroids

        else:
            raise ValueError(f"Unknown init method: {self.init_method}")

    def _assign_clusters(self, X: np.ndarray) -> np.ndarray:
        """Assign each point to nearest centroid."""
        distances = np.array([
            np.sum((X - c) ** 2, axis=1) for c in self.centroids
        ])
        return np.argmin(distances, axis=0)

    def _update_centroids(self, X: np.ndarray, labels: np.ndarray) -> np.ndarray:
        """Update centroids to mean of assigned points."""
        new_centroids = np.zeros_like(self.centroids)
        for i in range(self.n_clusters):
            mask = labels == i
            if np.any(mask):
                new_centroids[i] = X[mask].mean(axis=0)
            else:
                # Re-initialize empty cluster
                new_centroids[i] = X[np.random.randint(len(X))]
        return new_centroids

    def _compute_inertia(self, X: np.ndarray, labels: np.ndarray) -> float:
        """Compute sum of squared distances to centroids."""
        inertia = 0.0
        for i in range(self.n_clusters):
            mask = labels == i
            if np.any(mask):
                inertia += np.sum((X[mask] - self.centroids[i]) ** 2)
        return inertia

    def fit(self, X: np.ndarray) -> 'KMeans':
        """Fit K-means clustering."""
        if self.random_state is not None:
            np.random.seed(self.random_state)

        self.centroids = self._initialize_centroids(X)

        for iteration in range(self.max_iter):
            # Assign clusters
            labels = self._assign_clusters(X)

            # Update centroids
            new_centroids = self._update_centroids(X, labels)

            # Check convergence
            centroid_shift = np.max(np.sqrt(np.sum((new_centroids - self.centroids) ** 2, axis=1)))

            self.centroids = new_centroids
            self.labels = labels

            if centroid_shift < self.tolerance:
                self.converged = True
                self.n_iter = iteration + 1
                break

        self.n_iter = self.max_iter
        self.inertia = self._compute_inertia(X, self.labels)
        return self

    def predict(self, X: np.ndarray) -> np.ndarray:
        """Predict cluster labels for new data."""
        return self._assign_clusters(X)

    def fit_predict(self, X: np.ndarray) -> np.ndarray:
        self.fit(X)
        return self.labels


class KMedoids:
    """K-Medoids clustering (more robust to outliers)."""

    def __init__(self, n_clusters: int = 3, max_iter: int = 300,
                 random_state: int = None):
        self.n_clusters = n_clusters
        self.max_iter = max_iter
        self.random_state = random_state
        self.medoids = None
        self.labels = None

    def fit(self, X: np.ndarray) -> 'KMedoids':
        if self.random_state is not None:
            np.random.seed(self.random_state)

        n_samples = len(X)
        # Initialize medoids randomly
        medoid_indices = np.random.choice(n_samples, self.n_clusters, replace=False)
        self.medoids = X[medoid_indices].copy()

        for _ in range(self.max_iter):
            # Assign clusters
            distances = np.array([
                np.sum(np.abs(X - m), axis=1) for m in self.medoids
            ])
            labels = np.argmin(distances, axis=0)

            # Update medoids
            new_medoids = self.medoids.copy()
            for i in range(self.n_clusters):
                cluster_points = X[labels == i]
                if len(cluster_points) > 0:
                    # Find point that minimizes total distance to others in cluster
                    pairwise_dists = np.sum(np.abs(
                        cluster_points[:, np.newaxis] - cluster_points
                    ), axis=2)
                    medoid_idx = np.argmin(pairwise_dists.sum(axis=1))
                    new_medoids[i] = cluster_points[medoid_idx]

            if np.allclose(new_medoids, self.medoids):
                break
            self.medoids = new_medoids

        self.labels = labels
        return self


class DBSCAN:
    """DBSCAN clustering (density-based)."""

    def __init__(self, eps: float = 0.5, min_samples: int = 5):
        self.eps = eps
        self.min_samples = min_samples
        self.labels = None
        self.core_samples = None

    def _get_neighbors(self, X: np.ndarray, point_idx: int) -> np.ndarray:
        distances = np.sqrt(np.sum((X - X[point_idx]) ** 2, axis=1))
        return np.where(distances <= self.eps)[0]

    def fit(self, X: np.ndarray) -> 'DBSCAN':
        n_samples = len(X)
        labels = np.full(n_samples, -1)  # -1 = noise
        cluster_id = 0

        for i in range(n_samples):
            if labels[i] != -1:
                continue

            neighbors = self._get_neighbors(X, i)

            if len(neighbors) < self.min_samples:
                labels[i] = -1  # Noise
            else:
                # Start new cluster
                labels[i] = cluster_id
                seeds = list(neighbors)
                seeds.remove(i)

                for seed_idx in seeds:
                    if labels[seed_idx] == -1:
                        labels[seed_idx] = cluster_id
                    elif labels[seed_idx] != -1:
                        continue

                    labels[seed_idx] = cluster_id
                    new_neighbors = self._get_neighbors(X, seed_idx)
                    if len(new_neighbors) >= self.min_samples:
                        seeds.extend(new_neighbors)

                cluster_id += 1

        self.labels = labels
        return self


class HierarchicalClustering:
    """Agglomerative hierarchical clustering."""

    def __init__(self, n_clusters: int = 2, linkage: str = 'ward'):
        self.n_clusters = n_clusters
        self.linkage = linkage
        self.labels = None
        self.children = None

    def _compute_distances(self, clusters: List[np.ndarray], X: np.ndarray) -> np.ndarray:
        n = len(clusters)
        distances = np.full((n, n), np.inf)

        for i in range(n):
            for j in range(i + 1, n):
                if self.linkage == 'single':
                    dist = np.min(np.sqrt(np.sum(
                        (X[clusters[i]][:, np.newaxis] - X[clusters[j]]) ** 2, axis=2)))
                elif self.linkage == 'complete':
                    dist = np.max(np.sqrt(np.sum(
                        (X[clusters[i]][:, np.newaxis] - X[clusters[j]]) ** 2, axis=2)))
                elif self.linkage == 'average':
                    dist = np.mean(np.sqrt(np.sum(
                        (X[clusters[i]][:, np.newaxis] - X[clusters[j]]) ** 2, axis=2)))
                elif self.linkage == 'ward':
                    ci, cj = X[clusters[i]], X[clusters[j]]
                    ni, nj = len(ci), len(cj)
                    centroid_i, centroid_j = ci.mean(axis=0), cj.mean(axis=0)
                    dist = np.sqrt(ni * nj / (ni + nj)) * np.linalg.norm(centroid_i - centroid_j)
                else:
                    raise ValueError(f"Unknown linkage: {self.linkage}")

                distances[i, j] = distances[j, i] = dist

        return distances

    def fit(self, X: np.ndarray) -> 'HierarchicalClustering':
        n_samples = len(X)
        clusters = [np.array([i]) for i in range(n_samples)]

        while len(clusters) > self.n_clusters:
            distances = self._compute_distances(clusters, X)

            # Find closest pair
            min_dist = np.inf
            merge_i, merge_j = -1, -1

            for i in range(len(clusters)):
                for j in range(i + 1, len(clusters)):
                    if distances[i, j] < min_dist:
                        min_dist = distances[i, j]
                        merge_i, merge_j = i, j

            # Merge clusters
            merged = np.concatenate([clusters[merge_i], clusters[merge_j]])

            # Remove old clusters (remove higher index first)
            if merge_i > merge_j:
                clusters.pop(merge_i)
                clusters.pop(merge_j)
            else:
                clusters.pop(merge_j)
                clusters.pop(merge_i)

            clusters.append(merged)

        # Assign labels
        labels = np.zeros(len(X), dtype=int)
        for i, cluster in enumerate(clusters):
            labels[cluster] = i

        self.labels = labels
        return self


# Evaluation Metrics
def silhouette_score(X: np.ndarray, labels: np.ndarray) -> float:
    """Compute silhouette score."""
    n_samples = len(X)
    unique_labels = np.unique(labels)
    n_clusters = len(unique_labels)

    if n_clusters == 1:
        return 0.0

    silhouette_scores = []

    for i in range(n_samples):
        # a(i): average distance to points in same cluster
        same_cluster = labels == labels[i]
        same_cluster[i] = False  # Exclude self
        if np.any(same_cluster):
            a = np.mean(np.sqrt(np.sum((X[i] - X[same_cluster]) ** 2, axis=1)))
        else:
            a = 0

        # b(i): minimum average distance to other clusters
        b = np.inf
        for cluster_label in unique_labels:
            if cluster_label == labels[i]:
                continue
            other_cluster = labels == cluster_label
            if np.any(other_cluster):
                b = min(b, np.mean(np.sqrt(np.sum((X[i] - X[other_cluster]) ** 2, axis=1))))

        if max(a, b) > 0:
            silhouette_scores.append((b - a) / max(a, b))

    return np.mean(silhouette_scores) if silhouette_scores else 0.0


def adjusted_rand_index(labels_true: np.ndarray, labels_pred: np.ndarray) -> float:
    """Compute adjusted Rand index."""
    from itertools import combinations

    n_samples = len(labels_true)
    pairs = list(combinations(range(n_samples), 2))

    a = b = c = d = 0

    for i, j in pairs:
        same_true = labels_true[i] == labels_true[j]
        same_pred = labels_pred[i] == labels_pred[j]

        if same_true and same_pred:
            a += 1
        elif same_true and not same_pred:
            b += 1
        elif not same_true and same_pred:
            c += 1
        else:
            d += 1

    if a + b + c + d == 0:
        return 0.0

    ri = (a + d) / (a + b + c + d)

    # Expected RI
    expected_a = sum(
        np.sum(labels_true == l) * (np.sum(labels_true == l) - 1) / 2
        for l in np.unique(labels_true)
    ) * sum(
        np.sum(labels_pred == l) * (np.sum(labels_pred == l) - 1) / 2
        for l in np.unique(labels_pred)
    ) / (n_samples * (n_samples - 1) / 2) ** 2

    max_ri = 1.0
    min_ri = expected_a

    if max_ri - min_ri == 0:
        return 1.0

    return (ri - min_ri) / (max_ri - min_ri)


def find_optimal_k(X: np.ndarray, max_k: int = 10) -> Dict:
    """Find optimal number of clusters using elbow method and silhouette."""
    inertias = []
    silhouettes = []

    for k in range(2, max_k + 1):
        kmeans = KMeans(n_clusters=k, random_state=42)
        kmeans.fit(X)
        inertias.append(kmeans.inertia)
        silhouettes.append(silhouette_score(X, kmeans.labels))

    return {
        'inertias': inertias,
        'silhouettes': silhouettes,
        'best_k_elbow': np.argmin(np.diff(inertias, 2)) + 2 if len(inertias) > 2 else 2,
        'best_k_silhouette': np.argmax(silhouettes) + 2
    }


def demo_basic_kmeans():
    print("--- Basic K-Means ---")

    # Generate synthetic data
    X, y_true = make_blobs(n_samples=300, centers=4, cluster_std=0.6, random_state=42)

    kmeans = KMeans(n_clusters=4, random_state=42)
    kmeans.fit(X)

    print(f"Centroids:\n{kmeans.centroids}")
    print(f"Inertia: {kmeans.inertia:.4f}")
    print(f"Iterations: {kmeans.n_iter}")
    print(f"Converged: {kmeans.converged}")
    print(f"Silhouette score: {silhouette_score(X, kmeans.labels):.4f}")


def demo_kmeans_plusplus():
    print("\n--- K-Means++ vs Random Initialization ---")

    X, _ = make_blobs(n_samples=200, centers=3, cluster_std=1.0, random_state=42)

    for method in ['random', 'kmeans++']:
        inertias = []
        for _ in range(10):
            kmeans = KMeans(n_clusters=3, init_method=method, max_iter=100)
            kmeans.fit(X)
            inertias.append(kmeans.inertia)

        print(f"{method}: mean inertia = {np.mean(inertias):.4f}, std = {np.std(inertias):.4f}")


def demo_kmedoids():
    print("\n--- K-Medoids ---")

    X, _ = make_blobs(n_samples=200, centers=3, cluster_std=1.0, random_state=42)
    # Add outliers
    X = np.vstack([X, np.random.uniform(-10, 10, (10, 2))])

    kmedoids = KMedoids(n_clusters=3, random_state=42)
    kmedoids.fit(X)

    print(f"Medoids:\n{kmedoids.medoids}")
    print(f"Labels distribution: {np.bincount(kmedoids.labels + 1)}")


def demo_dbscan():
    print("\n--- DBSCAN ---")

    X, _ = make_blobs(n_samples=300, centers=3, cluster_std=0.5, random_state=42)

    dbscan = DBSCAN(eps=0.5, min_samples=5)
    dbscan.fit(X)

    unique_labels = np.unique(dbscan.labels)
    n_clusters = len(unique_labels) - (1 if -1 in unique_labels else 0)
    n_noise = np.sum(dbscan.labels == -1)

    print(f"Clusters found: {n_clusters}")
    print(f"Noise points: {n_noise}")
    print(f"Labels: {dbscan.labels[:20]}")


def demo_hierarchical():
    print("\n--- Hierarchical Clustering ---")

    X, _ = make_blobs(n_samples=100, centers=3, cluster_std=1.0, random_state=42)

    for linkage in ['single', 'complete', 'average', 'ward']:
        hc = HierarchicalClustering(n_clusters=3, linkage=linkage)
        hc.fit(X)
        print(f"{linkage}: silhouette = {silhouette_score(X, hc.labels):.4f}")


def demo_evaluation():
    print("\n--- Evaluation Metrics ---")

    X, y_true = make_blobs(n_samples=300, centers=4, cluster_std=0.6, random_state=42)

    kmeans = KMeans(n_clusters=4, random_state=42)
    kmeans.fit(X)

    print(f"Silhouette Score: {silhouette_score(X, kmeans.labels):.4f}")
    print(f"Adjusted Rand Index: {adjusted_rand_index(y_true, kmeans.labels):.4f}")


def demo_optimal_k():
    print("\n--- Finding Optimal K ---")

    X, _ = make_blobs(n_samples=300, centers=4, cluster_std=0.6, random_state=42)

    results = find_optimal_k(X, max_k=8)
    print(f"Inertias: {results['inertias']}")
    print(f"Silhouettes: {results['silhouettes']}")
    print(f"Best K (Elbow): {results['best_k_elbow']}")
    print(f"Best K (Silhouette): {results['best_k_silhouette']}")


def demo_image_compression():
    print("\n--- Image Compression with K-Means ---")

    # Create synthetic image
    np.random.seed(42)
    img = np.random.randint(0, 256, (64, 64, 3), dtype=np.uint8)
    original_shape = img.shape

    # Reshape to pixels
    pixels = img.reshape(-1, 3).astype(np.float32)

    # K-means for color quantization
    for k in [8, 16, 32]:
        kmeans = KMeans(n_clusters=k, random_state=42, max_iter=100)
        kmeans.fit(pixels)

        # Reconstruct image
        compressed = kmeans.centroids[kmeans.labels].astype(np.uint8)
        compressed_img = compressed.reshape(original_shape)

        # Calculate compression ratio
        original_bits = original_shape[0] * original_shape[1] * 24
        compressed_bits = (kmeans.centroids.nbytes + len(kmeans.labels) * np.log2(k)).astype(int)
        ratio = original_bits / compressed_bits

        print(f"K={k}: {ratio:.1f}x compression")


def main():
    print("=" * 60)
    print("K-MEANS CLUSTERING FROM SCRATCH")
    print("=" * 60)

    demo_basic_kmeans()
    demo_kmeans_plusplus()
    demo_kmedoids()
    demo_dbscan()
    demo_hierarchical()
    demo_evaluation()
    demo_optimal_k()
    demo_image_compression()

    # Interactive
    print("\n--- Interactive Mode ---")
    print("Try clustering (or press Enter to skip):")
    try:
        while True:
            print("\nCommands:")
            print("  kmeans k - run k-means with k clusters")
            print("  dbscan eps min_samples - run DBSCAN")
            print("  hierarchical k linkage - run hierarchical")
            print("  eval - evaluate clustering")
            print("  x - exit")
            cmd = input("> ").strip().split()

            if not cmd: continue
            if cmd[0] == 'kmeans':
                k = int(cmd[1]) if len(cmd) > 1 else 3
                X, _ = make_blobs(n_samples=200, centers=k, random_state=42)
                kmeans = KMeans(n_clusters=k, random_state=42)
                kmeans.fit(X)
                print(f"Inertia: {kmeans.inertia:.4f}, Silhouette: {silhouette_score(X, kmeans.labels):.4f}")
            elif cmd[0] == 'dbscan':
                eps = float(cmd[1]) if len(cmd) > 1 else 0.5
                ms = int(cmd[2]) if len(cmd) > 2 else 5
                X, _ = make_blobs(n_samples=200, centers=3, random_state=42)
                db = DBSCAN(eps=eps, min_samples=ms)
                db.fit(X)
                print(f"Clusters: {len(np.unique(db.labels)) - (1 if -1 in db.labels else 0)}")
            elif cmd[0] == 'x':
                break
    except (ValueError, KeyboardInterrupt, EOFError):
        print("\nSkipping interactive mode.")

    print("\n" + "=" * 60)
    print("Algorithm complete!")
    print("=" * 60)


if __name__ == "__main__":
    main()