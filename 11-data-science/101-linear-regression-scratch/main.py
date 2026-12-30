"""
Linear Regression from Scratch

Implementation of linear regression using gradient descent and normal equation,
with regularization options.
"""

import numpy as np
import matplotlib.pyplot as plt
from typing: List, Tuple, Optional
from dataclasses import dataclass
from abc import ABC, abstractmethod
import random


@dataclass
class LinearRegressionResult:
    weights: np.ndarray
    bias: float
    cost_history: List[float]
    iterations: int


class LinearRegression:
    """Linear Regression with multiple optimization methods."""

    def __init__(self, learning_rate: float = 0.01, iterations: int = 1000,
                 regularization: str = None, lambda_: float = 0.1):
        self.learning_rate = learning_rate
        self.iterations = iterations
        self.regularization = regularization  # 'l1', 'l2', or None
        self.lambda_ = lambda_
        self.weights = None
        self.bias = None
        self.cost_history = []

    def _compute_cost(self, X: np.ndarray, y: np.ndarray) -> float:
        """Compute mean squared error cost with regularization."""
        m = len(y)
        predictions = X @ self.weights + self.bias
        cost = np.mean((predictions - y) ** 2) / 2

        if self.regularization == 'l2':
            cost += (self.lambda_ / (2 * m)) * np.sum(self.weights ** 2)
        elif self.regularization == 'l1':
            cost += (self.lambda_ / m) * np.sum(np.abs(self.weights))

        return cost

    def _compute_gradients(self, X: np.ndarray, y: np.ndarray) -> Tuple[np.ndarray, float]:
        """Compute gradients for weights and bias."""
        m = len(y)
        predictions = X @ self.weights + self.bias
        error = predictions - y

        dw = (X.T @ error) / m
        db = np.mean(error)

        if self.regularization == 'l2':
            dw += (self.lambda_ / m) * self.weights
        elif self.regularization == 'l1':
            dw += (self.lambda_ / m) * np.sign(self.weights)

        return dw, db

    def fit_gradient_descent(self, X: np.ndarray, y: np.ndarray) -> 'LinearRegression':
        """Train using gradient descent."""
        n_samples, n_features = X.shape
        self.weights = np.zeros(n_features)
        self.bias = 0.0
        self.cost_history = []

        for i in range(self.iterations):
            dw, db = self._compute_gradients(X, y)
            self.weights -= self.learning_rate * dw
            self.bias -= self.learning_rate * db

            cost = self._compute_cost(X, y)
            self.cost_history.append(cost)

            if i % 100 == 0:
                print(f"Iteration {i}: Cost = {cost:.6f}")

        return self

    def fit_normal_equation(self, X: np.ndarray, y: np.ndarray) -> 'LinearRegression':
        """Train using normal equation (closed-form solution)."""
        # Add bias column
        X_b = np.c_[np.ones((X.shape[0], 1)), X]

        if self.regularization == 'l2':
            # Ridge regression closed form
            I = np.eye(X_b.shape[1])
            I[0, 0] = 0  # Don't regularize bias
            theta = np.linalg.inv(X_b.T @ X_b + self.lambda_ * I) @ X_b.T @ y
        else:
            theta = np.linalg.inv(X_b.T @ X_b) @ X_b.T @ y

        self.bias = theta[0]
        self.weights = theta[1:]
        self.cost_history = [self._compute_cost(X, y)]

        return self

    def fit_stochastic_gradient_descent(self, X: np.ndarray, y: np.ndarray,
                                         batch_size: int = 32) -> 'LinearRegression':
        """Train using mini-batch stochastic gradient descent."""
        n_samples, n_features = X.shape
        self.weights = np.zeros(n_features)
        self.bias = 0.0
        self.cost_history = []

        for epoch in range(self.iterations):
            # Shuffle data
            indices = np.random.permutation(n_samples)
            X_shuffled = X[indices]
            y_shuffled = y[indices]

            # Mini-batch updates
            for i in range(0, n_samples, batch_size):
                X_batch = X_shuffled[i:i+batch_size]
                y_batch = y_shuffled[i:i+batch_size]

                dw, db = self._compute_gradients(X_batch, y_batch)
                self.weights -= self.learning_rate * dw
                self.bias -= self.learning_rate * db

            cost = self._compute_cost(X, y)
            self.cost_history.append(cost)

            if epoch % 100 == 0:
                print(f"Epoch {epoch}: Cost = {cost:.6f}")

        return self

    def predict(self, X: np.ndarray) -> np.ndarray:
        return X @ self.weights + self.bias

    def score(self, X: np.ndarray, y: np.ndarray) -> float:
        """R-squared score."""
        y_pred = self.predict(X)
        ss_res = np.sum((y - y_pred) ** 2)
        ss_tot = np.sum((y - np.mean(y)) ** 2)
        return 1 - (ss_res / ss_tot)


class PolynomialRegression:
    """Polynomial regression using feature transformation."""

    def __init__(self, degree: int = 2, **kwargs):
        self.degree = degree
        self.linear_regression = LinearRegression(**kwargs)
        self.feature_means = None
        self.feature_stds = None

    def _poly_features(self, X: np.ndarray) -> np.ndarray:
        """Generate polynomial features."""
        n_samples = X.shape[0]
        X_poly = np.ones((n_samples, 1))

        for d in range(1, self.degree + 1):
            X_poly = np.hstack([X_poly, X ** d])

        return X_poly[:, 1:]  # Remove bias column (added by LinearRegression)

    def fit(self, X: np.ndarray, y: np.ndarray) -> 'PolynomialRegression':
        X_poly = self._poly_features(X)

        # Normalize features
        self.feature_means = np.mean(X_poly, axis=0)
        self.feature_stds = np.std(X_poly, axis=0) + 1e-8
        X_normalized = (X_poly - self.feature_means) / self.feature_stds

        self.linear_regression.fit_gradient_descent(X_normalized, y)
        return self

    def predict(self, X: np.ndarray) -> np.ndarray:
        X_poly = self._poly_features(X)
        X_normalized = (X_poly - self.feature_means) / self.feature_stds
        return self.linear_regression.predict(X_normalized)


class LogisticRegression:
    """Logistic regression for binary classification."""

    def __init__(self, learning_rate: float = 0.01, iterations: int = 1000,
                 regularization: str = None, lambda_: float = 0.1):
        self.learning_rate = learning_rate
        self.iterations = iterations
        self.regularization = regularization
        self.lambda_ = lambda_
        self.weights = None
        self.bias = None
        self.cost_history = []

    def _sigmoid(self, z: np.ndarray) -> np.ndarray:
        return 1 / (1 + np.exp(-np.clip(z, -500, 500)))

    def _compute_cost(self, X: np.ndarray, y: np.ndarray) -> float:
        m = len(y)
        z = X @ self.weights + self.bias
        h = self._sigmoid(z)
        # Avoid log(0)
        h = np.clip(h, 1e-15, 1 - 1e-15)
        cost = -np.mean(y * np.log(h) + (1 - y) * np.log(1 - h))

        if self.regularization == 'l2':
            cost += (self.lambda_ / (2 * m)) * np.sum(self.weights ** 2)
        elif self.regularization == 'l1':
            cost += (self.lambda_ / m) * np.sum(np.abs(self.weights))

        return cost

    def fit(self, X: np.ndarray, y: np.ndarray) -> 'LogisticRegression':
        n_samples, n_features = X.shape
        self.weights = np.zeros(n_features)
        self.bias = 0.0
        self.cost_history = []

        for i in range(self.iterations):
            z = X @ self.weights + self.bias
            h = self._sigmoid(z)

            dw = (X.T @ (h - y)) / len(y)
            db = np.mean(h - y)

            if self.regularization == 'l2':
                dw += (self.lambda_ / len(y)) * self.weights
            elif self.regularization == 'l1':
                dw += (self.lambda_ / len(y)) * np.sign(self.weights)

            self.weights -= self.learning_rate * dw
            self.bias -= self.learning_rate * db

            cost = self._compute_cost(X, y)
            self.cost_history.append(cost)

            if i % 100 == 0:
                print(f"Iteration {i}: Cost = {cost:.6f}")

        return self

    def predict_proba(self, X: np.ndarray) -> np.ndarray:
        return self._sigmoid(X @ self.weights + self.bias)

    def predict(self, X: np.ndarray, threshold: float = 0.5) -> np.ndarray:
        return (self.predict_proba(X) >= threshold).astype(int)


def demo_simple_linear():
    print("--- Simple Linear Regression ---")

    # Generate synthetic data
    np.random.seed(42)
    X = np.random.rand(100, 1) * 10
    y = 2.5 * X.squeeze() + 1.2 + np.random.randn(100) * 0.5

    # Train
    model = LinearRegression(learning_rate=0.01, iterations=500)
    model.fit_gradient_descent(X, y)

    print(f"Weights: {model.weights[0]:.4f}, Bias: {model.bias:.4f}")
    print(f"R-squared: {model.score(X, y):.4f}")

    # Compare with normal equation
    model_ne = LinearRegression()
    model_ne.fit_normal_equation(X, y)
    print(f"Normal Eq - Weights: {model_ne.weights[0]:.4f}, Bias: {model_ne.bias:.4f}")


def demo_multiple_linear():
    print("\n--- Multiple Linear Regression ---")

    # Generate data with multiple features
    np.random.seed(42)
    n_samples = 200
    X = np.random.randn(n_samples, 3)
    true_weights = np.array([1.5, -2.0, 0.7])
    true_bias = 2.5
    y = X @ true_weights + true_bias + np.random.randn(n_samples) * 0.5

    model = LinearRegression(learning_rate=0.05, iterations=1000)
    model.fit_gradient_descent(X, y)

    print(f"True weights: {true_weights}")
    print(f"Learned weights: {model.weights}")
    print(f"True bias: {true_bias}, Learned bias: {model.bias:.4f}")
    print(f"R-squared: {model.score(X, y):.4f}")


def demo_regularization():
    print("\n--- Regularization ---")

    # Generate data with noise
    np.random.seed(42)
    X = np.random.randn(100, 10)
    true_weights = np.array([1, 2, 0, 0, 0, 0, 0, 0, 0, 0])  # Only first 2 matter
    y = X @ true_weights + np.random.randn(100) * 0.5

    models = {
        'No Reg': LinearRegression(learning_rate=0.01, iterations=1000),
        'L1 (Lasso)': LinearRegression(learning_rate=0.01, iterations=1000, regularization='l1', lambda_=0.1),
        'L2 (Ridge)': LinearRegression(learning_rate=0.01, iterations=1000, regularization='l2', lambda_=1.0),
    }

    for name, model in models.items():
        model.fit_gradient_descent(X, y)
        print(f"{name}:")
        print(f"  Weights: {model.weights}")
        print(f"  Score: {model.score(X, y):.4f}")


def demo_polynomial():
    print("\n--- Polynomial Regression ---")

    # Generate non-linear data
    np.random.seed(42)
    X = np.linspace(0, 10, 50).reshape(-1, 1)
    y = 0.5 * X.squeeze() ** 2 - 2 * X.squeeze() + 1 + np.random.randn(50) * 2

    for degree in [1, 2, 3, 5]:
        model = PolynomialRegression(degree=degree, learning_rate=0.01, iterations=2000)
        model.fit(X, y)
        score = model.linear_regression.score(
            (model._poly_features(X) - model.feature_means) / model.feature_stds, y)
        print(f"Degree {degree}: R² = {score:.4f}")


def demo_logistic():
    print("\n--- Logistic Regression ---")

    # Generate binary classification data
    np.random.seed(42)
    X = np.random.randn(200, 2)
    y = (X[:, 0] + X[:, 1] > 0).astype(int)

    # Add some noise
    noise_idx = np.random.choice(200, 20, replace=False)
    y[noise_idx] = 1 - y[noise_idx]

    model = LogisticRegression(learning_rate=0.1, iterations=1000)
    model.fit(X, y)

    y_pred = model.predict(X)
    accuracy = np.mean(y_pred == y)
    print(f"Accuracy: {accuracy:.4f}")

    # Test probabilities
    probs = model.predict_proba(X[:5])
    print(f"Probabilities: {probs}")


def demo_sgd():
    print("\n--- Stochastic Gradient Descent ---")

    np.random.seed(42)
    X = np.random.randn(1000, 5)
    y = X @ np.array([1, 2, 3, 4, 5]) + np.random.randn(1000) * 0.1

    model = LinearRegression(learning_rate=0.01, iterations=100)
    model.fit_stochastic_gradient_descent(X, y, batch_size=64)

    print(f"Weights: {model.weights}")
    print(f"Score: {model.score(X, y):.4f}")


def demo_real_world():
    print("\n--- Real-World Example: House Prices ---")

    # Simulated housing data
    np.random.seed(42)
    n = 500

    # Features: size (sq ft), bedrooms, age, location_score
    size = np.random.normal(2000, 500, n)
    bedrooms = np.random.randint(1, 6, n)
    age = np.random.randint(0, 50, n)
    location = np.random.uniform(1, 10, n)

    X = np.column_stack([size, bedrooms, age, location])

    # Price formula with some noise
    price = (100 * size + 50000 * bedrooms - 1000 * age + 20000 * location +
             np.random.randn(n) * 50000)

    # Normalize features
    X_mean = X.mean(axis=0)
    X_std = X.std(axis=0)
    X_norm = (X - X_mean) / X_std

    model = LinearRegression(learning_rate=0.01, iterations=2000)
    model.fit_gradient_descent(X_norm, price)

    print(f"R-squared: {model.score(X_norm, price):.4f}")
    print(f"Feature importance:")
    features = ['Size', 'Bedrooms', 'Age', 'Location']
    for feat, w in zip(features, model.weights):
        print(f"  {feat}: {w:.2f}")


def main():
    print("=" * 60)
    print("LINEAR REGRESSION FROM SCRATCH")
    print("=" * 60)

    demo_simple_linear()
    demo_multiple_linear()
    demo_regularization()
    demo_polynomial()
    demo_logistic()
    demo_sgd()
    demo_real_world()

    # Interactive
    print("\n--- Interactive Mode ---")
    print("Try regression (or press Enter to skip):")
    try:
        while True:
            print("\nCommands:")
            print("  linear - simple linear regression")
            print("  multi - multiple linear regression")
            print("  poly deg - polynomial regression")
            print("  logistic - logistic regression")
            print("  x - exit")
            cmd = input("> ").strip().split()

            if not cmd: continue
            if cmd[0] == 'linear':
                demo_simple_linear()
            elif cmd[0] == 'multi':
                demo_multiple_linear()
            elif cmd[0] == 'poly':
                degree = int(cmd[1]) if len(cmd) > 1 else 2
                print(f"Polynomial degree {degree} demo:")
            elif cmd[0] == 'logistic':
                demo_logistic()
            elif cmd[0] == 'x':
                break
    except (ValueError, KeyboardInterrupt, EOFError):
        print("\nSkipping interactive mode.")

    print("\n" + "=" * 60)
    print("Algorithm complete!")
    print("=" * 60)


if __name__ == "__main__":
    main()