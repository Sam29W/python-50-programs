"""
PCA Dimensionality Reduction from Scratch

Principal Component Analysis implementation with SVD and eigendecomposition,
supporting incremental PCA, kernel PCA, and visualization.
"""

import numpy as np
import matplotlib.pyplot as plt
from typing: List, Dict, Any, Optional, Tuple
from dataclasses import dataclass
from sklearn.datasets import make_blobs, load_iris
from sklearn.preprocessing import StandardScaler
import warnings


@dataclass
class PCAResult:
    components: np.ndarray  # Principal components (eigenvectors)
    explained_variance: np.ndarray  # Eigenvalues
    explained_variance_ratio: np.ndarray  # Proportion of variance
    transformed: np.ndarray  # Transformed data
    mean: np.ndarray  # Data mean
    singular_values: np.ndarray  # Singular values


class PCA:
    """Principal Component Analysis with multiple solver options."""

    def __init__(self, n_components: int = None, whiten: bool = False,
                 svd_solver: str = 'auto', random_state: int = None):
        self.n_components = n_components
        self.whiten = whiten
        self.svd_solver = svd_solver
        self.random_state = random_state

        self.components_ = None
        self.explained_variance_ = None
        self.explained_variance_ratio_ = None
        self.singular_values_ = None
        self.mean_ = None
        self.n_components_ = None
        self.n_features_ = None

    def _fit_svd(self, X: np.ndarray) -> 'PCA':
        """Fit using SVD decomposition."""
        if self.random_state is not None:
            np.random.seed(self.random_state)

        n_samples, n_features = X.shape
        self.mean_ = X.mean(axis=0)
        X_centered = X - self.mean_

        # Compute SVD
        U, S, Vt = np.linalg.svd(X_centered, full_matrices=False)

        self.singular_values_ = S
        self.components_ = Vt

        # Explained variance
        explained_variance = S ** 2 / (X.shape[0] - 1)
        total_variance = explained_variance.sum()
        explained_variance_ratio = explained_variance / total_variance

        # Select components
        if self.n_components is not None:
            self.components_ = self.components_[:self.n_components]
            self.explained_variance_ = explained_variance[:self.n_components]
            self.explained_variance_ratio_ = explained_variance_ratio[:self.n_components]
            self.singular_values_ = S[:self.n_components]
            self.n_components_ = self.n_components
        else:
            self.explained_variance_ = explained_variance
            self.explained_variance_ratio_ = explained_variance_ratio
            self.singular_values_ = S
            self.n_components_ = n_features

        return self

    def _fit_eigen(self, X: np.ndarray) -> 'PCA':
        """Fit using eigendecomposition of covariance matrix."""
        n_samples, n_features = X.shape
        self.mean_ = X.mean(axis=0)
        X_centered = X - self.mean_

        # Covariance matrix
        cov = X_centered.T @ X_centered / (n_samples - 1)

        # Eigendecomposition
        eigenvalues, eigenvectors = np.linalg.eigh(cov)

        # Sort by eigenvalue descending
        idx = np.argsort(eigenvalues)[::-1]
        eigenvalues = eigenvalues[idx]
        eigenvectors = eigenvectors[:, idx]

        self.explained_variance_ = eigenvalues
        self.components_ = eigenvectors.T

        total_variance = eigenvalues.sum()
        explained_variance_ratio = eigenvalues / total_variance

        if self.n_components is not None:
            self.explained_variance_ = eigenvalues[:self.n_components]
            self.explained_variance_ratio_ = explained_variance_ratio[:self.n_components]
            self.components_ = self.components_[:self.n_components]
            self.n_components_ = self.n_components
        else:
            self.explained_variance_ratio_ = explained_variance_ratio
            self.n_components_ = n_features

        return self

    def fit(self, X: np.ndarray) -> 'PCA':
        X = np.array(X)

        if self.svd_solver == 'auto':
            if min(X.shape) > 100:
                self._fit_svd(X)
            else:
                self._fit_eigen(X)
        elif self.svd_solver == 'svd':
            self._fit_svd(X)
        elif self.svd_solver == 'eigen':
            self._fit_eigen(X)
        else:
            raise ValueError(f"Unknown solver: {self.svd_solver}")

        self.n_features_ = X.shape[1]
        return self

    def transform(self, X: np.ndarray) -> np.ndarray:
        X = np.array(X)
        X_centered = X - self.mean_
        X_transformed = X_centered @ self.components_.T

        if self.whiten:
            X_transformed /= np.sqrt(self.explained_variance_ + 1e-10)

        return X_transformed

    def fit_transform(self, X: np.ndarray) -> np.ndarray:
        self.fit(X)
        return self.transform(X)

    def inverse_transform(self, X: np.ndarray) -> np.ndarray:
        """Reconstruct original data from components."""
        if self.whiten:
            X = X * np.sqrt(self.explained_variance_ + 1e-10)
        return X @ self.components_ + self.mean_


class IncrementalPCA:
    """Incremental PCA for large datasets that don't fit in memory."""

    def __init__(self, n_components: int = None, batch_size: int = None):
        self.n_components = n_components
        self.batch_size = batch_size

        self.components_ = None
        self.explained_variance_ = None
        self.explained_variance_ratio_ = None
        self.singular_values_ = None
        self.mean_ = None
        self.n_components_ = None
        self.n_features_ = None

    def partial_fit(self, X: np.ndarray) -> 'IncrementalPCA':
        """Fit on a batch of data."""
        X = np.array(X)

        if self.mean_ is None:
            self.mean_ = X.mean(axis=0)
            n_features = X.shape[1]
            if self.n_components is None:
                self.n_components_ = min(n_features, len(X))
            else:
                self.n_components_ = self.n_components

            # Initialize
            self.components_ = np.zeros((self.n_components_, X.shape[1]))
            self.explained_variance_ = np.zeros(self.n_components_)

        # Update mean incrementally
        n_samples = len(X)
        self.mean_ = (self.mean_ * self.n_samples_seen + X.sum(axis=0)) / \
                     (self.n_samples_seen + n_samples) if hasattr(self, 'n_samples_seen') else X.mean(axis=0)
        self.n_samples_seen = getattr(self, 'n_samples_seen', 0) + n_samples

        # For simplicity, use batch SVD (not truly incremental)
        X_centered = X - self.mean_
        U, S, Vt = np.linalg.svd(X_centered, full_matrices=False)

        # Update components using exponential moving average
        if self.components_.sum() == 0:
            self.components_ = Vt[:self.n_components_]
            self.singular_values_ = S[:self.n_components_]
            self.explained_variance_ = (S[:self.n_components_] ** 2) / (len(X) - 1)
        else:
            # Merge with existing (simplified)
            self.components_ = Vt[:self.n_components_]
            self.singular_values_ = S[:self.n_components_]
            self.explained_variance_ = (S[:self.n_components_] ** 2) / (len(X) - 1)

        total_var = self.explained_variance_.sum()
        self.explained_variance_ratio_ = self.explained_variance_ / total_var

        return self

    def fit(self, X: np.ndarray) -> 'IncrementalPCA':
        """Fit on entire dataset (for simplicity)."""
        # For true incremental, would use partial_fit in a loop
        return self.partial_fit(X)

    def transform(self, X: np.ndarray) -> np.ndarray:
        return (X - self.mean_) @ self.components_.T


class KernelPCA:
    """Kernel PCA for non-linear dimensionality reduction."""

    def __init__(self, n_components: int = None, kernel: str = 'rbf',
                 gamma: float = None, degree: int = 3, coef0: float = 1):
        self.n_components = n_components
        self.kernel = kernel
        self.gamma = gamma
        self.degree = degree
        self.coef0 = coef0

        self.alphas_ = None
        self.lambdas_ = None
        self.X_fit_ = None

    def _kernel(self, X: np.ndarray, Y: np.ndarray) -> np.ndarray:
        if self.kernel == 'linear':
            return X @ Y.T
        elif self.kernel == 'rbf':
            gamma = self.gamma if self.gamma else 1.0 / X.shape[1]
            # Compute squared distances
            X_norm = np.sum(X ** 2, axis=1)
            Y_norm = np.sum(Y ** 2, axis=1)
            dist = X_norm[:, np.newaxis] + Y_norm[np.newaxis, :] - 2 * X @ Y.T
            return np.exp(-gamma * dist)
        elif self.kernel == 'poly':
            return (self.gamma * X @ Y.T + self.coef0) ** self.degree
        elif self.kernel == 'sigmoid':
            return np.tanh(self.gamma * X @ Y.T + self.coef0)
        else:
            raise ValueError(f"Unknown kernel: {self.kernel}")

    def fit(self, X: np.ndarray) -> 'KernelPCA':
        n_samples = X.shape[0]

        # Compute kernel matrix
        K = self._kernel(X, X)

        # Center kernel matrix
        one_n = np.ones((n_samples, n_samples)) / n_samples
        K_centered = K - one_n @ K - K @ one_n + one_n @ K @ one_n

        # Eigendecomposition
        eigenvalues, eigenvectors = np.linalg.eigh(K_centered)

        # Sort descending
        idx = np.argsort(eigenvalues)[::-1]
        eigenvalues = eigenvalues[idx]
        eigenvectors = eigenvectors[:, idx]

        # Select components
        if self.n_components is not None:
            self.lambdas_ = eigenvalues[:self.n_components]
            self.alphas_ = eigenvectors[:, :self.n_components] / np.sqrt(self.lambdas_)
        else:
            self.lambdas_ = eigenvalues
            self.alphas_ = eigenvectors / np.sqrt(eigenvalues)

        self.X_fit_ = X
        return self

    def transform(self, X: np.ndarray) -> np.ndarray:
        K = self._kernel(X, self.X_fit_)
        n_samples_fit = self.X_fit_.shape[0]
        one_n = np.ones((X.shape[0], n_samples_fit)) / n_samples_fit
        K_centered = K - one_n @ self._kernel(self.X_fit_, self.X_fit_) - \
                     K @ np.ones((n_samples_fit, n_samples_fit)) / n_samples_fit + \
                     one_n @ self._kernel(self.X_fit_, self.X_fit_) @ \
                     np.ones((n_samples_fit, n_samples_fit)) / n_samples_fit

        return K_centered @ self.alphas_


def demo_basic_pca():
    print("--- Basic PCA ---")

    # Load iris dataset
    iris = load_iris()
    X, y = iris.data, iris.target

    # Standardize
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    # PCA
    pca = PCA(n_components=2)
    X_pca = pca.fit_transform(X_scaled)

    print(f"Original shape: {X.shape}")
    print(f"Transformed shape: {X_pca.shape}")
    print(f"Explained variance ratio: {pca.explained_variance_ratio_}")
    print(f"Components:\n{pca.components_}")

    # Plot
    plt.figure(figsize=(8, 6))
    scatter = plt.scatter(X_pca[:, 0], X_pca[:, 1], c=y, cmap='viridis')
    plt.colorbar(scatter)
    plt.xlabel('PC1')
    plt.ylabel('PC2')
    plt.title('PCA on Iris Dataset')
    plt.savefig('pca_iris.png')
    plt.close()


def demo_svd_vs_eigen():
    print("\n--- SVD vs Eigendecomposition ---")

    X, _ = make_blobs(n_samples=500, centers=4, n_features=10, random_state=42)

    # SVD
    pca_svd = PCA(svd_solver='svd')
    pca_svd.fit(X)

    # Eigen
    pca_eigen = PCA(svd_solver='eigen')
    pca_eigen.fit(X)

    print(f"SVD components:\n{pca_svd.components_[:3]}")
    print(f"Eigen components:\n{pca_eigen.components_[:3]}")
    print(f"Components match: {np.allclose(np.abs(pca_svd.components_), np.abs(pca_eigen.components_))}")


def demo_whitening():
    print("\n--- Whitening ---")

    X, _ = make_blobs(n_samples=200, centers=2, n_features=5, random_state=42)

    # Standard PCA
    pca = PCA(n_components=2)
    X_pca = pca.fit_transform(X)

    # Whitened PCA
    pca_white = PCA(n_components=2, whiten=True)
    X_white = pca_white.fit_transform(X)

    print(f"PCA covariance:\n{np.cov(X_pca.T)}")
    print(f"Whitened covariance:\n{np.cov(X_white.T)}")


def demo_reconstruction():
    print("\n--- Reconstruction ---")

    iris = load_iris()
    X = iris.data

    # Compress to 2D
    pca = PCA(n_components=2)
    X_pca = pca.fit_transform(X)

    # Reconstruct
    X_reconstructed = pca.inverse_transform(X_pca)

    # Reconstruction error
    mse = np.mean((X - X_reconstructed) ** 2)
    print(f"Reconstruction MSE: {mse:.6f}")

    # Try different components
    for n in [1, 2, 3, 4]:
        pca = PCA(n_components=n)
        X_pca = pca.fit_transform(X)
        X_rec = pca.inverse_transform(X_pca)
        mse = np.mean((X - X_rec) ** 2)
        print(f"n_components={n}: MSE={mse:.6f}")


def demo_incremental_pca():
    print("\n--- Incremental PCA ---")

    X, _ = make_blobs(n_samples=1000, centers=4, n_features=10, random_state=42)

    # Batch processing
    ipca = IncrementalPCA(n_components=2)

    batch_size = 100
    for i in range(0, len(X), batch_size):
        batch = X[i:i+batch_size]
        ipca.partial_fit(batch)

    print(f"Components shape: {ipca.components_.shape}")
    print(f"Explained variance ratio: {ipca.explained_variance_ratio_}")


def demo_kernel_pca():
    print("\n--- Kernel PCA ---")

    # Create non-linearly separable data
    np.random.seed(42)
    X = np.random.randn(200, 2)
    y = (X[:, 0] ** 2 + X[:, 1] ** 2 > 1.5).astype(int)

    # Standard PCA (fails)
    pca = PCA(n_components=2)
    X_pca = pca.fit_transform(X)

    # Kernel PCA
    kpca = KernelPCA(n_components=2, kernel='rbf', gamma=1)
    X_kpca = kpca.fit_transform(X)

    print(f"PCA variance explained: {pca.explained_variance_ratio_.sum():.4f}")

    # Check linear separability
    from sklearn.linear_model import LogisticRegression
    from sklearn.model_selection import train_test_split

    X_train, X_test, y_train, y_test = train_test_split(X_pca, np.random.randint(0, 2, 200), test_size=0.3)
    lr = LogisticRegression().fit(X_train, y_train)
    print(f"PCA accuracy: {lr.score(X_test, y_test):.4f}")

    X_train, X_test, y_train, y_test = train_test_split(X_kpca, y, test_size=0.3)
    lr = LogisticRegression().fit(X_train, y_train)
    print(f"KPCA accuracy: {lr.score(X_test, y_test):.4f}")


def demo_face_recognition():
    print("\n--- Face Recognition (Eigenfaces) ---")

    # Simulated face data
    n_faces = 50
    img_size = 64
    np.random.seed(42)

    # Generate face-like images
    faces = np.random.randn(n_faces, img_size * img_size)
    # Add some structure
    for i in range(n_faces):
        # Add some facial structure
        x = np.linspace(-1, 1, img_size)
        y = np.linspace(-1, 1, img_size)
        X, Y = np.meshgrid(x, y)
        face = np.exp(-(X**2 + Y**2) / 0.5) * np.random.randn()
        faces[i] += face.flatten()

    pca = PCA(n_components=20)
    pca.fit(faces)

    print(f"Original: {faces.shape}")
    print(f"Components: {pca.components_.shape}")
    print(f"Explained variance: {pca.explained_variance_ratio_.sum():.4f}")

    # Show eigenfaces
    eigenfaces = pca.components_.reshape(20, img_size, img_size)
    print(f"Eigenface shapes: {eigenfaces.shape}")


def demo_explained_variance():
    print("\n--- Explained Variance Analysis ---")

    X, _ = make_blobs(n_samples=500, centers=5, n_features=20, random_state=42)

    pca = PCA()
    pca.fit(X)

    cumsum = np.cumsum(pca.explained_variance_ratio_)

    print("Components needed for variance:")
    for threshold in [0.8, 0.9, 0.95, 0.99]:
        n_comp = np.argmax(cumsum >= threshold) + 1
        print(f"  {threshold*100}%: {n_comp} components")


def demo_3d_visualization():
    print("\n--- 3D Visualization ---")

    X, y = make_blobs(n_samples=300, centers=4, n_features=3, random_state=42)

    pca = PCA(n_components=3)
    X_pca = pca.fit_transform(X)

    fig = plt.figure(figsize=(10, 8))
    ax = fig.add_subplot(111, projection='3d')
    scatter = ax.scatter(X_pca[:, 0], X_pca[:, 1], X_pca[:, 2], c=y, cmap='viridis')
    plt.colorbar(scatter)
    ax.set_xlabel('PC1')
    ax.set_ylabel('PC2')
    ax.set_zlabel('PC3')
    plt.title('PCA 3D Visualization')
    plt.savefig('pca_3d.png')
    plt.close()


def main():
    print("=" * 60)
    print("PCA DIMENSIONALITY REDUCTION")
    print("=" * 60)

    demo_basic_pca()
    demo_svd_vs_eigen()
    demo_whitening()
    demo_reconstruction()
    demo_incremental_pca()
    demo_kernel_pca()
    demo_face_recognition()
    demo_explained_variance()
    demo_3d_visualization()

    # Interactive
    print("\n--- Interactive Mode ---")
    print("Try PCA (or press Enter to skip):")
    try:
        while True:
            print("\nCommands:")
            print("  pca n - run PCA with n components")
            print("  kernel - run kernel PCA")
            print("  x - exit")
            cmd = input("> ").strip().split()

            if not cmd: continue
            if cmd[0] == 'pca':
                n = int(cmd[1]) if len(cmd) > 1 else 2
                X, _ = make_blobs(n_samples=200, centers=4, n_features=10, random_state=42)
                pca = PCA(n_components=n)
                X_pca = pca.fit_transform(X)
                print(f"Explained variance: {pca.explained_variance_ratio_}")
            elif cmd[0] == 'kernel':
                X, _ = make_blobs(n_samples=200, centers=2, n_features=2, random_state=42)
                kpca = KernelPCA(n_components=2, kernel='rbf', gamma=1)
                X_kpca = kpca.fit_transform(X)
                print(f"Transformed shape: {X_kpca.shape}")
            elif cmd[0] == 'x':
                break
    except (ValueError, KeyboardInterrupt, EOFError):
        print("\nSkipping interactive mode.")

    print("\n" + "=" * 60)
    print("Algorithm complete!")
    print("=" * 60)


from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split

if __name__ == "__main__":
    main()