"""
Anomaly Detection - Isolation Forest and Other Methods

Implementation of anomaly detection algorithms including Isolation Forest,
Local Outlier Factor, One-Class SVM, and statistical methods.
"""

import numpy as np
import matplotlib.pyplot as plt
from typing: List, Dict, Any, Optional, Tuple
from dataclasses import dataclass
from collections import Counter
import random
from scipy.spatial.distance import cdist
from scipy.stats import chi2


@dataclass
class AnomalyResult:
    scores: np.ndarray
    labels: np.ndarray  # -1 for anomaly, 1 for normal
    threshold: float


class IsolationForest:
    """Isolation Forest for anomaly detection."""

    def __init__(self, n_estimators: int = 100, max_samples: int = 256,
                 max_depth: int = None, contamination: float = 0.1,
                 random_state: int = None):
        self.n_estimators = n_estimators
        self.max_samples = max_samples
        self.max_depth = max_depth
        self.contamination = contamination
        self.random_state = random_state

        self.trees = []
        self.threshold = None

    class Node:
        def __init__(self, split_feature: int = None, split_value: float = None,
                     left: 'IsolationForest.Node' = None, right: 'IsolationForest.Node' = None,
                     size: int = 0, depth: int = 0):
            self.split_feature = split_feature
            self.split_value = split_value
            self.left = left
            self.right = right
            self.size = size
            self.depth = depth
            self.is_leaf = split_feature is None

    def _build_tree(self, X: np.ndarray, depth: int = 0) -> 'IsolationForest.Node':
        """Build a single isolation tree."""
        n_samples, n_features = X.shape

        # Stopping criteria
        max_depth = self.max_depth if self.max_depth else int(np.log2(n_samples))
        if n_samples <= 1 or depth >= max_depth:
            return self.Node(size=n_samples, depth=depth)

        # Random feature
        feature = np.random.randint(X.shape[1])
        split_value = np.random.uniform(X[:, feature].min(), X[:, feature].max())

        # Split
        left_mask = X[:, feature] < split_value
        right_mask = ~left_mask

        if np.sum(left_mask) == 0 or np.sum(right_mask) == 0:
            return self.Node(size=n_samples, depth=depth)

        left = self._build_tree(X[left_mask], depth + 1)
        right = self._build_tree(X[right_mask], depth + 1)

        return self.Node(split_feature=feature, split_value=split_value,
                        left=left, right=right, size=n_samples, depth=depth)

    def _path_length(self, x: np.ndarray, node: 'IsolationForest.Node', depth: int = 0) -> float:
        """Compute path length for a sample."""
        if node.is_leaf:
            # Add correction factor
            return depth + self._c(node.size)

        if x[node.split_feature] < node.split_value:
            return self._path_length(x, node.left, depth + 1)
        else:
            return self._path_length(x, node.right, depth + 1)

    def _c(self, n: int) -> float:
        """Correction factor for path length."""
        if n <= 1:
            return 0
        return 2 * (np.log(n - 1) + 0.5772156649) - 2 * (n - 1) / n

    def fit(self, X: np.ndarray) -> 'IsolationForest':
        if self.random_state is not None:
            np.random.seed(self.random_state)

        n_samples = X.shape[0]
        self.trees = []

        for _ in range(self.n_estimators):
            # Subsample
            sample_size = min(self.max_samples, X.shape[0])
            indices = np.random.choice(X.shape[0], sample_size, replace=False)
            X_sample = X[indices]

            tree = self._build_tree(X_sample)
            self.trees.append(tree)

        # Compute anomaly scores for training data to set threshold
        scores = self.decision_function(X)
        self.threshold = np.percentile(scores, 100 * (1 - self.contamination))

        return self

    def _compute_score(self, x: np.ndarray) -> float:
        """Compute anomaly score for a single sample."""
        path_lengths = [self._path_length(x, tree) for tree in self.trees]
        avg_path = np.mean(path_lengths)

        # Normalize by average path length of unsuccessful search
        n = len(self.trees[0].size) if hasattr(self.trees[0], 'size') else 256
        c_n = self._c(256)  # approximate
        score = 2 ** (-avg_path / c_n)
        return score

    def decision_function(self, X: np.ndarray) -> np.ndarray:
        """Compute anomaly scores (higher = more anomalous)."""
        scores = np.array([self._compute_score(x) for x in X])
        return scores

    def predict(self, X: np.ndarray) -> np.ndarray:
        scores = self.decision_function(X)
        return np.where(scores > self.threshold, -1, 1)


class LocalOutlierFactor:
    """Local Outlier Factor (LOF) for anomaly detection."""

    def __init__(self, n_neighbors: int = 20, contamination: float = 0.1):
        self.n_neighbors = n_neighbors
        self.contamination = contamination
        self.threshold = None

    def _kneighbors(self, X: np.ndarray, n_neighbors: int) -> Tuple[np.ndarray, np.ndarray]:
        """Find k-nearest neighbors."""
        distances = cdist(X, X)
        neighbors = np.argsort(distances, axis=1)[:, 1:n_neighbors+1]
        distances = np.sort(distances, axis=1)[:, 1:n_neighbors+1]
        return distances, neighbors

    def _local_reachability_density(self, distances: np.ndarray, neighbors: np.ndarray) -> np.ndarray:
        """Compute local reachability density."""
        lrd = np.zeros(len(distances))
        for i in range(len(distances)):
            # Reachability distance = max(distance, k-distance of neighbor)
            reach_dists = np.maximum(distances[i],
                                     np.max(cdist(X[neighbors[i]], X), axis=1))
            lrd[i] = len(distances[i]) / np.sum(reach_dists) if np.sum(reach_dists) > 0 else 0
        return lrd

    def fit(self, X: np.ndarray) -> 'LocalOutlierFactor':
        self.X_train = X

        distances, neighbors = self._kneighbors(X, self.n_neighbors)
        self.lrd = self._local_reachability_density(distances, neighbors)

        # Compute LOF scores
        lof_scores = np.zeros(len(X))
        for i in range(len(X)):
            neighbor_lrds = self.lrd[neighbors[i]]
            lrd_i = self.lrd[i]
            lof_scores[i] = np.mean(neighbor_lrds) / lrd_i if lrd_i > 0 else 1.0

        self.negative_outlier_factor = lof_scores
        self.threshold = np.percentile(lof_scores, 100 * (1 - self.contamination))

        return self

    def decision_function(self, X: np.ndarray) -> np.ndarray:
        """Compute LOF scores for new data."""
        # For simplicity, compute on training data
        return self.negative_outlier_factor

    def predict(self, X: np.ndarray) -> np.ndarray:
        scores = self.decision_function(X)
        return np.where(scores > self.threshold, -1, 1)


class OneClassSVM:
    """One-Class SVM for anomaly detection (simplified)."""

    def __init__(self, nu: float = 0.1, kernel: str = 'rbf', gamma: float = 'scale'):
        self.nu = nu
        self.kernel = kernel
        self.gamma = gamma
        self.threshold = None
        self.support_vectors = None
        self.dual_coef = None

    def _rbf_kernel(self, X: np.ndarray, Y: np.ndarray) -> np.ndarray:
        if self.gamma == 'scale':
            gamma = 1.0 / X.shape[1]
        else:
            gamma = self.gamma

        dist_sq = np.sum(X**2, axis=1).reshape(-1, 1) + \
                  np.sum(Y**2, axis=1).reshape(1, -1) - 2 * X @ Y.T
        return np.exp(-gamma * dist_sq)

    def fit(self, X: np.ndarray) -> 'OneClassSVM':
        # Simplified one-class SVM using kernel PCA
        K = self._rbf_kernel(X, X)

        # Center kernel matrix
        n = len(X)
        one_n = np.ones((n, n)) / n
        K_centered = K - one_n @ K - K @ one_n + one_n @ K @ one_n

        # Eigendecomposition
        eigvals, eigvecs = np.linalg.eigh(K_centered)

        # Sort descending
        idx = np.argsort(eigvals)[::-1]
        eigvals = eigvals[idx]
        eigvecs = eigvecs[:, idx]

        # Keep top components
        n_components = max(1, int(len(eigvals) * (1 - self.nu)))
        self.eigenvalues = eigvals[:n_components]
        self.eigenvectors = eigvecs[:, :n_components]

        # Compute scores on training data
        scores = self.decision_function(X)
        self.threshold = np.percentile(scores, 100 * self.nu)

        return self

    def decision_function(self, X: np.ndarray) -> np.ndarray:
        K = self._rbf_kernel(X, self.X_train)
        n = len(self.X_train)
        one_n = np.ones((X.shape[0], n)) / n
        K_centered = K - one_n @ self.K_train - K @ one_n + one_n @ self.K_train @ one_n

        # Project onto eigenvectors
        scores = np.sum((K_centered @ self.eigenvectors) ** 2 / self.eigenvalues, axis=1)
        return scores

    def predict(self, X: np.ndarray) -> np.ndarray:
        scores = self.decision_function(X)
        return np.where(scores > self.threshold, -1, 1)

    def fit(self, X: np.ndarray) -> 'OneClassSVM':
        self.X_train = X
        self.K_train = self._rbf_kernel(X, X)
        return self.fit(X)  # Recursive call to main fit


class EllipticEnvelope:
    """Robust covariance estimation for anomaly detection."""

    def __init__(self, contamination: float = 0.1):
        self.contamination = contamination
        self.location = None
        self.covariance = None
        self.threshold = None

    def fit(self, X: np.ndarray) -> 'EllipticEnvelope':
        from scipy.stats import chi2

        # Robust mean and covariance (Minimum Covariance Determinant)
        n_samples, n_features = X.shape

        # Simple robust estimation using MCD approximation
        # For simplicity, use regular mean/cov with iterative reweighting
        self.location = np.median(X, axis=0)
        X_centered = X - self.location
        self.covariance = np.cov(X_centered.T)

        # Mahalanobis distances
        inv_cov = np.linalg.inv(self.covariance)
        mahal = np.sum(X_centered @ inv_cov * X_centered, axis=1)

        # Threshold based on chi-square distribution
        self.threshold = chi2.ppf(1 - self.contamination, X.shape[1])

        return self

    def decision_function(self, X: np.ndarray) -> np.ndarray:
        X_centered = X - self.location
        inv_cov = np.linalg.inv(self.covariance)
        mahal = np.sum(X_centered @ inv_cov * X_centered, axis=1)
        return mahal

    def predict(self, X: np.ndarray) -> np.ndarray:
        scores = self.decision_function(X)
        return np.where(scores > self.threshold, -1, 1)


class StatisticalAnomalyDetector:
    """Statistical methods for anomaly detection."""

    @staticmethod
    def z_score(X: np.ndarray, threshold: float = 3.0) -> np.ndarray:
        """Z-score based anomaly detection."""
        z_scores = np.abs((X - X.mean(axis=0)) / (X.std(axis=0) + 1e-8))
        return np.any(z_scores > threshold, axis=1)

    @staticmethod
    def modified_z_score(X: np.ndarray, threshold: float = 3.5) -> np.ndarray:
        """Modified Z-score using median and MAD."""
        median = np.median(X, axis=0)
        mad = np.median(np.abs(X - median), axis=0)
        modified_z = 0.6745 * (X - median) / (mad + 1e-8)
        return np.any(np.abs(modified_z) > threshold, axis=1)

    @staticmethod
    def iqr_method(X: np.ndarray, factor: float = 1.5) -> np.ndarray:
        """Interquartile range method."""
        Q1 = np.percentile(X, 25, axis=0)
        Q3 = np.percentile(X, 75, axis=0)
        IQR = Q3 - Q1
        lower = Q1 - factor * IQR
        upper = Q3 + factor * IQR
        outliers = (X < lower) | (X > upper)
        return np.any(outliers, axis=1)

    @staticmethod
    def grubbs_test(X: np.ndarray, alpha: float = 0.05) -> bool:
        """Grubbs' test for single outlier."""
        n = len(X)
        X_mean = np.mean(X)
        X_std = np.std(X, ddof=1)
        G = np.max(np.abs(X - X_mean)) / X_std

        # Critical value
        from scipy.stats import t
        t_crit = t.ppf(1 - alpha / (2 * n), n - 2)
        G_crit = (n - 1) / np.sqrt(n) * np.sqrt(t_crit**2 / (n - 2 + t_crit**2))

        return G > G_crit


def demo_isolation_forest():
    print("--- Isolation Forest ---")

    # Generate data with anomalies
    np.random.seed(42)
    n_samples = 300

    # Normal data
    X_normal = np.random.randn(250, 2)

    # Anomalies
    X_outliers = np.random.uniform(-5, 5, (50, 2))

    X = np.vstack([X_normal, X_outliers])
    y_true = np.array([1] * 250 + [-1] * 50)

    # Fit Isolation Forest
    iso = IsolationForest(n_estimators=50, contamination=0.1, random_state=42)
    iso.fit(X)

    # Predict
    y_pred = iso.predict(X)
    scores = iso.decision_function(X)

    accuracy = np.mean(y_pred == np.where(np.arange(300) < 250, 1, -1))
    print(f"Accuracy: {accuracy:.4f}")
    print(f"Threshold: {iso.threshold:.4f}")


def demo_lof():
    print("\n--- Local Outlier Factor ---")

    np.random.seed(42)
    X = np.random.randn(200, 2)
    X[:20] = np.random.uniform(-5, 5, (20, 2))  # Outliers

    lof = LocalOutlierFactor(n_neighbors=10, contamination=0.1)
    lof.fit(X)

    y_pred = lof.predict(X)
    scores = lof.decision_function(X)

    print(f"LOF threshold: {lof.threshold:.4f}")
    print(f"Anomalies detected: {np.sum(y_pred == -1)}")


def demo_ocsvm():
    print("\n--- One-Class SVM ---")

    np.random.seed(42)
    X = np.random.randn(200, 2)
    X[:20] = np.random.uniform(-5, 5, (20, 2))

    ocsvm = OneClassSVM(nu=0.1, kernel='rbf', gamma=0.5)
    ocsvm.fit(X)

    y_pred = ocsvm.predict(X)
    scores = ocsvm.decision_function(X)

    print(f"OCSVM threshold: {ocsvm.threshold:.4f}")
    print(f"Anomalies detected: {np.sum(y_pred == -1)}")


def demo_elliptic_envelope():
    print("\n--- Elliptic Envelope ---")

    np.random.seed(42)
    # Generate correlated data
    mean = [0, 0]
    cov = [[1, 0.8], [0.8, 1]]
    X = np.random.multivariate_normal(mean, cov, 200)
    X[:10] = np.random.uniform(-5, 5, (10, 2))  # Outliers

    ee = EllipticEnvelope(contamination=0.05)
    ee.fit(X)

    y_pred = ee.predict(X)
    print(f"Elliptic Envelope anomalies: {np.sum(y_pred == -1)}")


def demo_statistical():
    print("\n--- Statistical Methods ---")

    np.random.seed(42)
    X = np.random.randn(100, 3)
    X[:5] = np.random.uniform(10, 20, (5, 3))  # Outliers

    stat = StatisticalAnomalyDetector()

    z_outliers = StatisticalAnomalyDetector.z_score(X)
    mod_z_outliers = StatisticalAnomalyDetector.modified_z_score(X)
    iqr_outliers = StatisticalAnomalyDetector.iqr_method(X)

    print(f"Z-score outliers: {np.sum(z_outliers)}")
    print(f"Modified Z-score outliers: {np.sum(mod_z_outliers)}")
    print(f"IQR outliers: {np.sum(iqr_outliers)}")


def demo_high_dimensional():
    print("\n--- High-Dimensional Anomaly Detection ---")

    np.random.seed(42)
    n_samples = 500
    n_features = 50

    # Normal data
    X_normal = np.random.randn(450, n_features)

    # Anomalies: different distribution
    X_outliers = np.random.uniform(-5, 5, (50, n_features))

    X = np.vstack([X_normal, X_outliers])
    y_true = np.array([1] * 450 + [-1] * 50)

    # Test methods
    methods = {
        'IsolationForest': IsolationForest(contamination=0.1, random_state=42),
        'LOF': LocalOutlierFactor(contamination=0.1),
        'EllipticEnvelope': EllipticEnvelope(contamination=0.1),
    }

    for name, model in methods.items():
        model.fit(X)
        y_pred = model.predict(X)
        acc = np.mean(y_pred == np.where(np.arange(500) < 450, 1, -1))
        print(f"{name}: Accuracy = {acc:.4f}")


def demo_time_series_anomaly():
    print("\n--- Time Series Anomaly Detection ---")

    # Generate time series with anomalies
    np.random.seed(42)
    n = 500
    t = np.arange(n)

    # Normal signal
    signal = np.sin(0.05 * t) + 0.5 * np.sin(0.1 * t)
    noise = np.random.randn(n) * 0.1
    signal = signal + noise

    # Add anomalies
    anomaly_indices = [100, 150, 250, 400]
    signal[anomaly_indices] += np.random.uniform(3, 5, len(anomaly_indices))

    # Sliding window features
    window_size = 10
    X = np.array([signal[i:i+window_size] for i in range(len(signal) - window_size)])

    # Detect anomalies using reconstruction error
    from sklearn.decomposition import PCA
    pca = PCA(n_components=2)
    X_pca = pca.fit_transform(X)
    X_rec = pca.inverse_transform(X_pca)
    reconstruction_error = np.mean((X - X_rec) ** 2, axis=1)

    threshold = np.percentile(reconstruction_error, 95)
    anomalies = reconstruction_error > threshold

    print(f"Anomalies detected: {np.sum(anomalies)}")
    print(f"True anomaly indices: {anomaly_indices}")
    print(f"Detected indices: {np.where(anomalies)[0]}")


def demo_multivariate():
    print("\n--- Multivariate Anomaly Detection ---")

    np.random.seed(42)
    n = 500

    # Correlated features
    mean = [0, 0, 0]
    cov = [[1, 0.8, 0.5],
           [0.8, 1, 0.6],
           [0.5, 0.6, 1]]

    X = np.random.multivariate_normal([0, 0, 0], cov, 500)
    X[:20] = np.random.uniform(-5, 5, (20, 3))  # Outliers

    # Mahalanobis distance
    X_mean = np.mean(X, axis=0)
    X_centered = X - X.mean(axis=0)
    cov = np.cov(X.T)
    inv_cov = np.linalg.inv(cov)
    mahal = np.sum(X_centered @ np.linalg.inv(np.cov(X.T)) * X_centered, axis=1)

    threshold = np.percentile(mahal, 95)
    outliers = mahal > threshold

    print(f"Mahalanobis outliers: {np.sum(outliers)}")


def main():
    print("=" * 60)
    print("ANOMALY DETECTION - ISOLATION FOREST AND OTHER METHODS")
    print("=" * 60)

    demo_isolation_forest()
    demo_lof()
    demo_ocsvm()
    demo_elliptic_envelope()
    demo_statistical()
    demo_high_dimensional()
    demo_time_series_anomaly()
    demo_multivariate()

    # Interactive
    print("\n--- Interactive Mode ---")
    print("Try anomaly detection (or press Enter to skip):")
    try:
        while True:
            print("\nCommands:")
            print("  iso - Isolation Forest")
            print("  lof - Local Outlier Factor")
            print("  stat - statistical methods")
            print("  x - exit")
            cmd = input("> ").strip()

            if cmd == 'iso':
                demo_isolation_forest()
            elif cmd == 'lof':
                demo_lof()
            elif cmd == 'stat':
                demo_statistical()
            elif cmd == 'x':
                break
    except (ValueError, KeyboardInterrupt, EOFError):
        print("\nSkipping interactive mode.")

    print("\n" + "=" * 60)
    print("Algorithm complete!")
    print("=" * 60)


if __name__ == "__main__":
    main()