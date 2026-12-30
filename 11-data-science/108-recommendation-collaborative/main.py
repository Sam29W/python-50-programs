"""
Recommendation System - Collaborative Filtering

Implementation of collaborative filtering recommendation systems including
user-based, item-based, matrix factorization (SVD), and hybrid approaches.
"""

import numpy as np
import matplotlib.pyplot as plt
from typing: List, Dict, Any, Optional, Tuple, Set
from dataclasses import dataclass
from collections import defaultdict, Counter
import random
from scipy.sparse import csr_matrix
from scipy.optimize import minimize


@dataclass
class RecommendationResult:
    user_id: int
    item_id: int
    predicted_rating: float
    actual_rating: float = None


class RecommenderBase:
    """Base class for recommenders."""

    def __init__(self):
        self.user_ratings = {}
        self.item_ratings = {}
        self.global_mean = 0.0

    def fit(self, ratings: List[Tuple[int, int, float]]) -> 'RecommenderBase':
        """Fit recommender on ratings data."""
        self.user_ratings = defaultdict(dict)
        self.item_ratings = defaultdict(dict)
        all_ratings = []

        for user_id, item_id, rating in ratings:
            self.user_ratings[user_id][item_id] = rating
            self.item_ratings[item_id][user_id] = rating
            all_ratings.append(rating)

        self.global_mean = np.mean(all_ratings)
        return self

    def predict(self, user_id: int, item_id: int) -> float:
        raise NotImplementedError


class UserBasedCF(RecommenderBase):
    """User-based collaborative filtering."""

    def __init__(self, k: int = 30, min_similarity: float = 0.1,
                 similarity_metric: str = 'cosine'):
        super().__init__()
        self.k = k
        self.min_similarity = min_similarity
        self.similarity_metric = similarity_metric
        self.user_similarities = None

    def _cosine_similarity(self, user1: int, user2: int) -> float:
        """Compute cosine similarity between two users."""
        items1 = set(self.user_ratings[user1].keys())
        items2 = set(self.user_ratings[user2].keys())
        common = items1 & items2

        if len(common) < 2:
            return 0.0

        ratings1 = np.array([self.user_ratings[user1][i] for i in common])
        ratings2 = np.array([self.user_ratings[user2][i] for i in common])

        # Center ratings
        ratings1_c = ratings1 - np.mean(ratings1)
        ratings2_c = ratings2 - np.mean(ratings2)

        numerator = np.dot(ratings1_c, ratings2_c)
        denom = np.linalg.norm(ratings1_c) * np.linalg.norm(ratings2_c)

        if denom == 0:
            return 0.0
        return numerator / denom

    def _pearson_similarity(self, user1: int, user2: int) -> float:
        """Compute Pearson correlation similarity."""
        items1 = set(self.user_ratings[user1].keys())
        items2 = set(self.user_ratings[user2].keys())
        common = items1 & items2

        if len(common) < 2:
            return 0.0

        ratings1 = np.array([self.user_ratings[user1][i] for i in common])
        ratings2 = np.array([self.user_ratings[user2][i] for i in common])

        # Pearson correlation
        corr_matrix = np.corrcoef(ratings1, ratings2)
        return corr_matrix[0, 1] if not np.isnan(corr_matrix[0, 1]) else 0.0

    def _jaccard_similarity(self, user1: int, user2: int) -> float:
        """Compute Jaccard similarity on items."""
        items1 = set(self.user_ratings[user1].keys())
        items2 = set(self.user_ratings[user2].keys())
        intersection = len(items1 & items2)
        union = len(items1 | items2)
        return intersection / union if union > 0 else 0.0

    def _compute_user_similarities(self):
        """Compute all user-user similarities."""
        users = list(self.user_ratings.keys())
        n_users = len(users)
        self.user_similarities = np.zeros((n_users, n_users))

        user_to_idx = {u: i for i, u in enumerate(users)}

        for i in range(n_users):
            for j in range(i + 1, n_users):
                u1, u2 = users[i], users[j]

                if self.similarity_metric == 'cosine':
                    sim = self._cosine_similarity(u1, u2)
                elif self.similarity_metric == 'pearson':
                    sim = self._pearson_similarity(u1, u2)
                elif self.similarity_metric == 'jaccard':
                    sim = self._jaccard_similarity(u1, u2)
                else:
                    sim = 0.0

                self.user_similarities[i, j] = sim
                self.user_similarities[j, i] = sim

    def fit(self, ratings: List[Tuple[int, int, float]]) -> 'UserBasedCF':
        super().fit(ratings)
        self._compute_user_similarities()
        return self

    def predict(self, user_id: int, item_id: int) -> float:
        """Predict rating for user-item pair."""
        if user_id not in self.user_ratings:
            return self.global_mean

        if item_id not in self.item_ratings:
            # User's average rating
            user_ratings = list(self.user_ratings[user_id].values())
            return np.mean(user_ratings) if user_ratings else self.global_mean

        # Find k-nearest neighbors who rated this item
        users_who_rated = list(self.item_ratings[item_id].keys())

        if not users_who_rated:
            return self.global_mean

        # Get user index
        users = list(self.user_ratings.keys())
        user_idx = users.index(user_id) if user_id in users else -1

        if user_idx == -1:
            return self.global_mean

        # Find similarities with users who rated this item
        similarities = []
        for other_user in users_who_rated:
            other_idx = users.index(other_user)
            sim = self.user_similarities[user_idx, other_idx]
            if sim >= self.min_similarity:
                rating = self.user_ratings[other_user][item_id]
                similarities.append((sim, rating))

        if not similarities:
            return self.global_mean

        # Weighted average
        similarities.sort(key=lambda x: -x[0])
        top_k = similarities[:self.k]

        weighted_sum = sum(sim * rating for sim, rating in top_k)
        sim_sum = sum(sim for sim, _ in top_k)

        if sim_sum == 0:
            return self.global_mean

        return weighted_sum / sim_sum


class ItemBasedCF(RecommenderBase):
    """Item-based collaborative filtering."""

    def __init__(self, k: int = 30, min_similarity: float = 0.1):
        super().__init__()
        self.k = k
        self.min_similarity = min_similarity
        self.item_similarities = None

    def _cosine_similarity(self, item1: int, item2: int) -> float:
        users1 = set(self.item_ratings[item1].keys())
        users2 = set(self.item_ratings[item2].keys())
        common = users1 & users2

        if len(common) < 2:
            return 0.0

        ratings1 = np.array([self.item_ratings[item1][u] for u in common])
        ratings2 = np.array([self.item_ratings[item2][u] for u in common])

        # Center ratings
        r1_c = ratings1 - np.mean(ratings1)
        r2_c = ratings2 - np.mean(ratings2)

        num = np.dot(r1_c, r2_c)
        denom = np.linalg.norm(r1_c) * np.linalg.norm(r2_c)

        return num / denom if denom > 0 else 0.0

    def _adjusted_cosine(self, item1: int, item2: int) -> float:
        """Adjusted cosine similarity (center by user)."""
        users1 = set(self.item_ratings[item1].keys())
        users2 = set(self.item_ratings[item2].keys())
        common = users1 & users2

        if len(common) < 2:
            return 0.0

        # Compute user means
        user_means = {}
        for u in common:
            ratings = list(self.user_ratings[u].values())
            user_means[u] = np.mean(ratings)

        ratings1 = np.array([self.item_ratings[item1][u] - user_means[u] for u in common])
        ratings2 = np.array([self.item_ratings[item2][u] - user_means[u] for u in common])

        num = np.dot(ratings1, ratings2)
        denom = np.linalg.norm(ratings1) * np.linalg.norm(ratings2)

        return num / denom if denom > 0 else 0.0

    def _compute_item_similarities(self):
        items = list(self.item_ratings.keys())
        n_items = len(items)
        self.item_similarities = np.zeros((n_items, n_items))

        item_to_idx = {i: i for i in items}

        for i in range(n_items):
            for j in range(i + 1, n_items):
                sim = self._adjusted_cosine(items[i], items[j])
                self.item_similarities[i, j] = sim
                self.item_similarities[j, i] = sim

    def fit(self, ratings: List[Tuple[int, int, float]]) -> 'ItemBasedCF':
        super().fit(ratings)
        self._compute_item_similarities()
        return self

    def predict(self, user_id: int, item_id: int) -> float:
        if user_id not in self.user_ratings:
            return self.global_mean

        if item_id not in self.item_ratings:
            user_ratings = list(self.user_ratings[user_id].values())
            return np.mean(user_ratings) if user_ratings else self.global_mean

        # Find items user has rated
        user_rated = set(self.user_ratings[user_id].keys())

        # Find similar items that user has rated
        similarities = []
        items = list(self.item_ratings.keys())
        item_idx = items.index(item_id) if item_id in items else -1

        if item_idx == -1:
            return self.global_mean

        for other_item in user_rated:
            other_idx = items.index(other_item)
            sim = self.item_similarities[item_idx, other_idx]
            if sim >= self.min_similarity:
                rating = self.user_ratings[user_id][other_item]
                similarities.append((sim, rating))

        if not similarities:
            return self.global_mean

        similarities.sort(key=lambda x: -x[0])
        top_k = similarities[:self.k]

        weighted_sum = sum(sim * rating for sim, rating in top_k)
        sim_sum = sum(sim for sim, _ in top_k)

        if sim_sum == 0:
            return self.global_mean

        return weighted_sum / sim_sum


class MatrixFactorization(RecommenderBase):
    """Matrix Factorization using SGD (SVD++ style)."""

    def __init__(self, n_factors: int = 50, learning_rate: float = 0.01,
                 reg_user: float = 0.02, reg_item: float = 0.02,
                 reg_bias: float = 0.01, n_epochs: int = 50,
                 random_state: int = None):
        super().__init__()
        self.n_factors = n_factors
        self.lr = learning_rate
        self.reg_user = reg_user
        self.reg_item = reg_item
        self.reg_bias = reg_bias
        self.n_epochs = n_epochs
        self.random_state = random_state

        self.user_factors = None
        self.item_factors = None
        self.user_bias = None
        self.item_bias = None
        self.user_to_idx = {}
        self.item_to_idx = {}
        self.idx_to_user = {}
        self.idx_to_item = {}

    def _init_factors(self, n_users: int, n_items: int):
        if self.random_state is not None:
            np.random.seed(self.random_state)

        self.user_factors = np.random.normal(0, 0.1, (n_users, self.n_factors))
        self.item_factors = np.random.normal(0, 0.1, (n_items, self.n_factors))
        self.user_bias = np.zeros(n_users)
        self.item_bias = np.zeros(n_items)

    def _predict_rating(self, u_idx: int, i_idx: int) -> float:
        pred = self.global_mean + self.user_bias[u_idx] + self.item_bias[i_idx]
        pred += np.dot(self.user_factors[u_idx], self.item_factors[i_idx])
        return pred

    def fit(self, ratings: List[Tuple[int, int, float]]) -> 'MatrixFactorization':
        super().fit(ratings)

        # Map users and items to indices
        users = list(self.user_ratings.keys())
        items = list(self.item_ratings.keys())

        self.user_to_idx = {u: i for i, u in enumerate(users)}
        self.item_to_idx = {i: i for i, i in enumerate(items)}
        self.idx_to_user = {i: u for u, i in self.user_to_idx.items()}
        self.idx_to_item = {i: i for i, i in self.item_to_idx.items()}

        n_users = len(users)
        n_items = len(items)

        self._init_factors(n_users, n_items)

        # Convert ratings to indexed format
        indexed_ratings = []
        for user_id, item_id, rating in self.ratings:
            u_idx = self.user_to_idx[user_id]
            i_idx = self.item_to_idx[item_id]
            indexed_ratings.append((u_idx, i_idx, rating))

        # SGD training
        for epoch in range(self.n_epochs):
            np.random.shuffle(indexed_ratings)

            for u_idx, i_idx, rating in indexed_ratings:
                # Prediction
                pred = self._predict_rating(u_idx, i_idx)
                error = rating - pred

                # Gradients
                user_f = self.user_factors[u_idx]
                item_f = self.item_factors[i_idx]

                # Update factors
                self.user_factors[u_idx] += self.lr * (error * item_f - self.reg_user * user_f)
                self.item_factors[i_idx] += self.lr * (error * user_f - self.reg_item * item_f)

                # Update biases
                self.user_bias[u_idx] += self.lr * (error - self.reg_bias * self.user_bias[u_idx])
                self.item_bias[i_idx] += self.lr * (error - self.reg_bias * self.item_bias[i_idx])

        return self

    def predict(self, user_id: int, item_id: int) -> float:
        if user_id not in self.user_to_idx or item_id not in self.item_to_idx:
            return self.global_mean

        u_idx = self.user_to_idx[user_id]
        i_idx = self.item_to_idx[item_id]

        return self._predict_rating(u_idx, i_idx)

    def predict_all(self, user_id: int) -> Dict[int, float]:
        """Predict ratings for all items for a user."""
        if user_id not in self.user_to_idx:
            return {}

        u_idx = self.user_to_idx[user_id]
        predictions = {}

        for item_id, i_idx in self.item_to_idx.items():
            pred = self._predict_rating(u_idx, i_idx)
            predictions[item_id] = pred

        return predictions


class SVDRecommender:
    """SVD-based recommender using scipy.sparse.linalg.svds."""

    def __init__(self, n_factors: int = 50):
        self.n_factors = n_factors
        self.U = None
        self.sigma = None
        self.Vt = None
        self.user_means = None
        self.user_to_idx = {}
        self.item_to_idx = {}

    def fit(self, ratings: List[Tuple[int, int, float]]) -> 'SVDRecommender':
        # Build rating matrix
        users = sorted(set(u for u, _, _ in ratings))
        items = sorted(set(i for _, i, _ in ratings))

        self.user_to_idx = {u: i for i, u in enumerate(ratings)}
        self.item_to_idx = {i: i for i, i in enumerate(items)}

        n_users = len(ratings)
        n_items = len(items)

        # Build rating matrix
        R = np.zeros((n_users, n_items))
        user_means = {}

        for u, i, r in ratings:
            u_idx = self.user_to_idx[u]
            i_idx = self.item_to_idx[i]
            R[u_idx, i_idx] = r
            if u not in user_means:
                user_means[u] = []
            user_means[u].append(r)

        # Compute user means for centering
        for u, mean in user_means.items():
            user_means[u] = np.mean(mean)

        # Center ratings
        R_centered = R.copy()
        for u, i, r in ratings:
            u_idx = self.user_to_idx[u]
            i_idx = self.item_to_idx[i]
            R_centered[u_idx, i_idx] = r - user_means[u]

        # SVD
        from scipy.sparse.linalg import svds
        U, sigma, Vt = svds(R_centered, k=self.n_factors)

        # svds returns ascending, reverse
        self.U = U[:, ::-1]
        self.sigma = sigma[::-1]
        self.Vt = Vt[::-1, :]
        self.user_means = {u: user_means[u] for u in user_means}
        self.user_to_idx = user_to_idx
        self.item_to_idx = item_to_idx

        return self

    def predict(self, user_id: int, item_id: int) -> float:
        if user_id not in self.user_to_idx or item_id not in self.item_to_idx:
            return 0.0

        u_idx = self.user_to_idx[user_id]
        i_idx = self.item_to_idx[item_id]

        pred = self.user_means.get(user_id, 0) + \
               np.dot(self.U[u_idx] * self.sigma, self.Vt[:, i_idx])

        return pred


def demo_user_based_cf():
    print("--- User-Based Collaborative Filtering ---")

    # Sample ratings: (user_id, item_id, rating)
    ratings = [
        (1, 1, 5), (1, 2, 3), (1, 3, 4),
        (2, 1, 4), (2, 2, 2), (2, 4, 5),
        (3, 1, 3), (3, 3, 5), (3, 4, 2),
        (4, 2, 4), (4, 3, 3), (4, 4, 5),
        (5, 1, 2), (5, 2, 5), (5, 4, 3),
    ]

    model = UserBasedCF(k=2, similarity_metric='pearson')
    model.fit(ratings)

    # Predict
    pred = model.predict(1, 4)
    print(f"Predicted rating for user 1, item 4: {pred:.2f}")

    # Recommend for user 1
    all_items = set()
    for u in model.user_ratings:
        all_items.update(model.user_ratings[u].keys())

    user_items = set(model.user_ratings[1].keys())
    unrated = all_items - user_items

    recommendations = []
    for item in unrated:
        pred = model.predict(1, item)
        recommendations.append((item, pred))

    recommendations.sort(key=lambda x: -x[1])
    print(f"Recommendations for user 1: {recommendations}")


def demo_item_based_cf():
    print("\n--- Item-Based Collaborative Filtering ---")

    ratings = [
        (1, 1, 5), (1, 2, 3), (1, 3, 4),
        (2, 1, 4), (2, 2, 2), (2, 4, 5),
        (3, 1, 3), (3, 3, 5), (3, 4, 2),
        (4, 2, 4), (4, 3, 3), (4, 4, 5),
        (5, 1, 2), (5, 2, 5), (5, 4, 3),
    ]

    model = ItemBasedCF(k=2)
    model.fit(ratings)

    pred = model.predict(1, 4)
    print(f"Predicted rating for user 1, item 4: {pred:.2f}")


def demo_matrix_factorization():
    print("\n--- Matrix Factorization (SGD) ---")

    # Generate synthetic ratings
    np.random.seed(42)
    n_users = 50
    n_items = 30
    n_factors = 10

    # True factors
    U_true = np.random.randn(50, n_factors)
    V_true = np.random.randn(30, n_factors)
    user_bias = np.random.randn(50) * 0.1
    item_bias = np.random.randn(30) * 0.1
    global_mean = 3.5

    ratings = []
    for u in range(n_users):
        for i in range(n_items):
            if np.random.rand() < 0.3:  # 30% observed
                rating = global_mean + user_bias[u] + item_bias[i] + \
                         np.dot(U_true[u], V_true[i]) + np.random.randn() * 0.1
                rating = np.clip(rating, 1, 5)
                ratings.append((u, i, rating))

    print(f"Generated {len(ratings)} ratings from {n_users} users, {n_items} items")

    model = MatrixFactorization(n_factors=10, learning_rate=0.01, n_epochs=30)
    model.fit(ratings)

    # Test predictions
    test_user = 0
    predictions = model.predict_all(test_user)
    sorted_preds = sorted(predictions.items(), key=lambda x: -x[1])
    print(f"Top 5 recommendations for user {test_user}: {sorted_preds[:5]}")


def demo_svd_recommender():
    print("\n--- SVD Recommender ---")

    np.random.seed(42)
    ratings = []
    for u in range(20):
        for i in range(10):
            if np.random.rand() < 0.5:
                ratings.append((u, i, np.random.randint(1, 6)))

    model = SVDRecommender(n_factors=5)
    model.fit(ratings)

    pred = model.predict(0, 5)
    print(f"Prediction for user 0, item 5: {pred:.2f}")


def demo_evaluation():
    print("\n--- Model Evaluation ---")

    np.random.seed(42)
    n_users = 100
    n_items = 50

    # Generate data
    U = np.random.randn(100, 5)
    V = np.random.randn(50, 5)
    ratings = []
    for u in range(100):
        for i in range(50):
            if np.random.rand() < 0.2:
                rating = 3 + np.dot(np.random.randn(5), np.random.randn(5)) + np.random.randn() * 0.5
                rating = np.clip(rating, 1, 5)
                ratings.append((u, i, rating))

    # Split
    np.random.shuffle(ratings)
    train_size = int(0.8 * len(ratings))
    train_ratings = ratings[:train_size]
    test_ratings = ratings[train_size:]

    # Train models
    models = {
        'User CF': UserBasedCF(k=10),
        'Item CF': ItemBasedCF(k=10),
        'MF': MatrixFactorization(n_factors=10, n_epochs=20),
    }

    for name, model in models.items():
        model.fit(train_ratings)

        # Evaluate
        errors = []
        for u, i, r in test_ratings:
            pred = model.predict(u, i)
            errors.append((pred - r) ** 2)

        rmse = np.sqrt(np.mean(errors))
        print(f"{name}: RMSE = {rmse:.4f}")


def demo_implicit_feedback():
    print("\n--- Implicit Feedback (Alternating Least Squares) ---")

    # Implicit feedback: binary (click/no-click)
    class ImplicitALS:
        def __init__(self, n_factors: int = 50, reg: float = 0.01, alpha: float = 40):
            self.n_factors = n_factors
            self.reg = reg
            self.alpha = alpha

        def fit(self, user_items: Dict[int, Set[int]], n_users: int, n_items: int,
                iterations: int = 10):
            # Confidence matrix
            n_users, n_items = n_users, n_items

            X = np.random.rand(n_users, 10)
            Y = np.random.rand(n_items, 10)

            # Build confidence matrix
            C = np.zeros((n_users, n_items))
            for u, items in user_items.items():
                for i in items:
                    C[u, i] = 1 + self.alpha

            for iteration in range(iterations):
                # Update X (user factors)
                for u in range(n_users):
                    # Items user interacted with
                    items = [i for i in range(n_items) if C[u, i] > 1]
                    if not items:
                        continue

                    Y_sub = Y[items]
                    C_u = C[u, items]
                    A = Y_sub.T @ np.diag(C_u) @ Y_sub + np.eye(10)
                    b = Y_sub.T @ C_u
                    X[u] = np.linalg.solve(A, b)

                # Update Y (item factors)
                for i in range(n_items):
                    users = [u for u in range(n_users) if C[u, i] > 1]
                    if not users:
                        continue

                    X_sub = X[users]
                    C_i = C[users, i]
                    A = X_sub.T @ np.diag(C_i) @ X_sub + np.eye(10)
                    b = X_sub.T @ C_i
                    Y[i] = np.linalg.solve(A, b)

            self.user_factors = X
            self.item_factors = Y
            return self

    # Demo with synthetic data
    print("Implicit ALS implementation shown (conceptual)")


def demo_hybrid():
    print("\n--- Hybrid Recommender ---")

    class HybridRecommender:
        def __init__(self, models: List[Tuple[RecommenderBase, float]]):
            self.models = models

        def fit(self, ratings):
            for model, weight in self.models:
                model.fit(ratings)

        def predict(self, user_id: int, item_id: int) -> float:
            predictions = []
            total_weight = 0

            for model, weight in self.models:
                try:
                    pred = model.predict(user_id, item_id)
                    if pred is not None:
                        predictions.append(pred * weight)
                        total_weight += weight
                except:
                    continue

            if total_weight == 0:
                return 0.0
            return sum(predictions) / total_weight

    ratings = [
        (1, 1, 5), (1, 2, 3), (1, 3, 4),
        (2, 1, 4), (2, 2, 2), (2, 4, 5),
        (3, 1, 3), (3, 3, 5), (3, 4, 2),
    ]

    user_cf = UserBasedCF(k=2)
    item_cf = ItemBasedCF(k=2)
    mf = MatrixFactorization(n_factors=5, n_epochs=20)

    hybrid = HybridRecommender([
        (user_cf, 0.3),
        (item_cf, 0.3),
        (mf, 0.4)
    ])

    hybrid.fit(ratings)
    pred = hybrid.predict(1, 4)
    print(f"Hybrid prediction: {pred:.2f}")


def demo_evaluation_metrics():
    print("\n--- Evaluation Metrics ---")

    def rmse(predictions: List[float], targets: List[float]) -> float:
        return np.sqrt(np.mean((np.array(predictions) - np.array(targets)) ** 2))

    def mae(predictions: List[float], targets: List[float]) -> float:
        return np.mean(np.abs(np.array(predictions) - np.array(targets)))

    def precision_at_k(recommended: List[int], relevant: Set[int], k: int) -> float:
        if k == 0:
            return 0.0
        rec_k = set(recommended[:k])
        return len(rec_k & relevant) / k

    def recall_at_k(recommended: List[int], relevant: Set[int], k: int) -> float:
        if len(relevant) == 0:
            return 0.0
        rec_k = set(recommended[:k])
        return len(rec_k & relevant) / len(relevant)

    def ndcg_at_k(recommended: List[int], relevant: Set[int], k: int) -> float:
        if k == 0:
            return 0.0
        dcg = 0.0
        for i, item in enumerate(recommended[:k]):
            if item in relevant:
                dcg += 1 / math.log2(i + 2)

        ideal_dcg = sum(1 / math.log2(i + 2) for i in range(min(k, len(relevant))))
        return dcg / ideal_dcg if ideal_dcg > 0 else 0.0

    def map_at_k(recommended: List[int], relevant: Set[int], k: int) -> float:
        if k == 0 or len(relevant) == 0:
            return 0.0
        ap = 0.0
        hits = 0
        for i, item in enumerate(recommended[:k]):
            if item in relevant:
                hits += 1
                ap += hits / (i + 1)
        return ap / min(k, len(relevant))

    # Demo
    relevant = {1, 3, 5, 7}
    recommended = [1, 2, 3, 4, 5, 6, 7, 8]

    print(f"Precision@5: {precision_at_k(recommended, relevant, 5):.4f}")
    print(f"Recall@5: {recall_at_k(recommended, relevant, 5):.4f}")
    print(f"NDCG@5: {ndcg_at_k(recommended, relevant, 5):.4f}")
    print(f"MAP@5: {map_at_k(recommended, relevant, 5):.4f}")


def demo_cold_start():
    print("\n--- Cold Start Problem ---")

    class ContentBasedRecommender:
        def __init__(self):
            self.item_features = {}
            self.item_profiles = {}

        def fit(self, items: List[int], features: Dict[int, np.ndarray]):
            self.item_features = features
            # Build item profiles
            for item, feat in features.items():
                self.item_profiles[item] = feat / (np.linalg.norm(feat) + 1e-8)

        def predict(self, user_id: int, item_id: int, user_profile: np.ndarray) -> float:
            if item_id not in self.item_profiles:
                return 0.0
            return np.dot(user_profile, self.item_profiles[item_id])

    # Demo
    cb = ContentBasedRecommender()
    item_features = {
        1: np.array([1, 0, 1, 0]),  # Action movie
        2: np.array([0, 1, 0, 1]),  # Romance
        3: np.array([1, 0, 0, 1]),  # Action + Romance
    }
    cb.fit([1, 2, 3], item_features)

    user_profile = np.array([0.8, 0.1, 0.1, 0.9])  # Likes action & romance
    pred = cb.predict(1, 2, user_profile)
    print(f"Content-based prediction: {pred:.4f}")


def main():
    print("=" * 60)
    print("RECOMMENDATION SYSTEM - COLLABORATIVE FILTERING")
    print("=" * 60)

    demo_user_based_cf()
    demo_item_based_cf()
    demo_matrix_factorization()
    demo_svd_recommender()
    demo_evaluation()
    demo_implicit_feedback()
    demo_hybrid()
    demo_evaluation_metrics()
    demo_cold_start()

    # Interactive
    print("\n--- Interactive Mode ---")
    print("Try recommender (or press Enter to skip):")
    try:
        while True:
            print("\nCommands:")
            print("  usercf - user-based CF")
            print("  itemcf - item-based CF")
            print("  mf - matrix factorization")
            print("  eval - evaluation metrics")
            print("  x - exit")
            cmd = input("> ").strip()

            if cmd == 'usercf':
                demo_user_based_cf()
            elif cmd == 'itemcf':
                demo_item_based_cf()
            elif cmd == 'mf':
                demo_matrix_factorization()
            elif cmd == 'eval':
                demo_evaluation_metrics()
            elif cmd == 'x':
                break
    except (ValueError, KeyboardInterrupt, EOFError):
        print("\nSkipping interactive mode.")

    print("\n" + "=" * 60)
    print("Algorithm complete!")
    print("=" * 60)


import math
if __name__ == "__main__":
    main()