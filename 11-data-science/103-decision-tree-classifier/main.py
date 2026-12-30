"""
Decision Tree Classifier from Scratch

Implementation of decision tree classifier with entropy/Gini impurity,
pruning, and feature importance.
"""

import numpy as np
import matplotlib.pyplot as plt
from typing: List, Dict, Any, Optional, Tuple
from dataclasses import dataclass, field
from collections import Counter
import random
from sklearn.datasets import make_classification, load_iris
from sklearn.model_selection import train_test_split


@dataclass
class TreeNode:
    """Node in decision tree."""
    feature_idx: int = None
    threshold: float = None
    left: 'TreeNode' = None
    right: 'TreeNode' = None
    value: Any = None  # For leaf nodes
    samples: int = 0
    impurity: float = 0.0
    class_distribution: Dict = field(default_factory=dict)

    def is_leaf(self) -> bool:
        return self.value is not None


class DecisionTreeClassifier:
    """Decision tree classifier with multiple splitting criteria."""

    def __init__(self, criterion: str = 'gini', max_depth: int = None,
                 min_samples_split: int = 2, min_samples_leaf: int = 1,
                 min_impurity_decrease: float = 0.0, max_features: int = None,
                 random_state: int = None):
        self.criterion = criterion
        self.max_depth = max_depth
        self.min_samples_split = min_samples_split
        self.min_samples_leaf = min_samples_leaf
        self.min_impurity_decrease = min_impurity_decrease
        self.max_features = max_features
        self.random_state = random_state

        self.root = None
        self.n_classes = None
        self.n_features = None
        self.feature_importances_ = None

    def _impurity(self, y: np.ndarray) -> float:
        """Compute impurity of labels."""
        if len(y) == 0:
            return 0.0

        counts = np.bincount(y)
        probs = counts / len(y)

        if self.criterion == 'gini':
            return 1.0 - np.sum(probs ** 2)
        elif self.criterion == 'entropy':
            return -np.sum(probs * np.log2(probs + 1e-10))
        else:
            raise ValueError(f"Unknown criterion: {self.criterion}")

    def _information_gain(self, y: np.ndarray, left_y: np.ndarray, right_y: np.ndarray) -> float:
        """Compute information gain from split."""
        parent_impurity = self._impurity(y)
        n = len(y)
        n_left = len(left_y)
        n_right = len(right_y)

        if n_left == 0 or n_right == 0:
            return 0.0

        child_impurity = (n_left / n) * self._impurity(left_y) + \
                        (n_right / n) * self._impurity(right_y)

        return parent_impurity - child_impurity

    def _best_split(self, X: np.ndarray, y: np.ndarray) -> Tuple[Optional[int], Optional[float]]:
        """Find best split for a node."""
        n_samples, n_features = X.shape

        if n_samples < self.min_samples_split:
            return None, None

        # Select features to consider
        if self.max_features is not None:
            feature_indices = np.random.choice(n_features, self.max_features, replace=False)
        else:
            feature_indices = range(n_features)

        best_gain = -1
        best_feature = None
        best_threshold = None

        for feature_idx in feature_indices:
            feature_values = X[:, feature_idx]
            unique_values = np.unique(feature_values)

            # Try thresholds at midpoints
            thresholds = (unique_values[:-1] + unique_values[1:]) / 2

            for threshold in thresholds:
                left_mask = feature_values <= threshold
                right_mask = feature_values > threshold

                left_y = y[left_mask]
                right_y = y[right_mask]

                if len(left_y) < self.min_samples_leaf or len(right_y) < self.min_samples_leaf:
                    continue

                gain = self._information_gain(y, left_y, right_y)

                if gain > best_gain and gain >= self.min_impurity_decrease:
                    best_gain = gain
                    best_feature = feature_idx
                    best_threshold = threshold

        return best_feature, best_threshold

    def _build_tree(self, X: np.ndarray, y: np.ndarray, depth: int = 0) -> TreeNode:
        """Recursively build decision tree."""
        node = TreeNode()
        node.samples = len(y)
        node.impurity = self._impurity(y)

        # Class distribution
        unique, counts = np.unique(y, return_counts=True)
        node.class_distribution = dict(zip(unique.tolist(), counts.tolist()))

        # Check stopping criteria
        if (self.max_depth is not None and depth >= self.max_depth) or \
           len(y) < self.min_samples_split or \
           node.impurity == 0:
            node.value = Counter(y).most_common(1)[0][0]
            return node

        # Find best split
        best_feature, best_threshold = self._best_split(X, y)

        if best_feature is None:
            node.value = Counter(y).most_common(1)[0][0]
            return node

        # Split
        left_mask = X[:, best_feature] <= best_threshold
        right_mask = X[:, best_feature] > best_threshold

        # Create child nodes
        node.feature_idx = best_feature
        node.threshold = best_threshold
        node.left = self._build_tree(X[left_mask], y[left_mask], depth + 1)
        node.right = self._build_tree(X[right_mask], y[right_mask], depth + 1)

        # Feature importance
        gain = self._information_gain(y, y[left_mask], y[right_mask])
        self._feature_importance[best_feature] += gain * len(y)

        return node

    def fit(self, X: np.ndarray, y: np.ndarray) -> 'DecisionTreeClassifier':
        if self.random_state is not None:
            np.random.seed(self.random_state)
            random.seed(self.random_state)

        self.n_classes = len(np.unique(y))
        self.n_features = X.shape[1]
        self._feature_importance = np.zeros(X.shape[1])

        self.root = self._build_tree(X, y)

        # Normalize feature importances
        total = self._feature_importance.sum()
        if total > 0:
            self.feature_importances_ = self._feature_importance / total

        return self

    def _predict_sample(self, x: np.ndarray) -> int:
        node = self.root
        while not node.is_leaf():
            if x[node.feature_idx] <= node.threshold:
                node = node.left
            else:
                node = node.right
        return node.value

    def predict(self, X: np.ndarray) -> np.ndarray:
        return np.array([self._predict_sample(x) for x in X])

    def predict_proba(self, X: np.ndarray) -> np.ndarray:
        """Predict class probabilities."""
        n_samples = len(X)
        probas = np.zeros((n_samples, self.n_classes))

        for i, x in enumerate(X):
            node = self.root
            while not node.is_leaf():
                if x[node.feature_idx] <= node.threshold:
                    node = node.left
                else:
                    node = node.right

            # Use class distribution at leaf
            total = sum(node.class_distribution.values())
            for cls, count in node.class_distribution.items():
                probas[i, cls] = count / total

        return probas

    def print_tree(self, node: TreeNode = None, indent: str = ""):
        """Print tree structure."""
        if node is None:
            node = self.root

        if node.is_leaf():
            print(f"{indent}Leaf: class={node.value}, samples={node.samples}")
        else:
            print(f"{indent}Node: feature={node.feature_idx}, threshold={node.threshold:.4f}, "
                  f"samples={node.samples}, impurity={node.impurity:.4f}")
            self.print_tree(node.left, indent + "  L: ")
            self.print_tree(node.right, indent + "  R: ")


class RandomForestClassifier:
    """Random Forest ensemble of decision trees."""

    def __init__(self, n_estimators: int = 100, max_depth: int = None,
                 min_samples_split: int = 2, min_samples_leaf: int = 1,
                 max_features: str = 'sqrt', bootstrap: bool = True,
                 random_state: int = None):
        self.n_estimators = n_estimators
        self.max_depth = max_depth
        self.min_samples_split = min_samples_split
        self.min_samples_leaf = min_samples_leaf
        self.max_features = max_features
        self.bootstrap = bootstrap
        self.random_state = random_state

        self.trees = []
        self.feature_importances_ = None

    def fit(self, X: np.ndarray, y: np.ndarray) -> 'RandomForestClassifier':
        if self.random_state is not None:
            np.random.seed(self.random_state)

        n_samples, n_features = X.shape
        self.trees = []

        for i in range(self.n_estimators):
            # Bootstrap sample
            if self.bootstrap:
                indices = np.random.choice(n_samples, n_samples, replace=True)
                X_sample = X[indices]
                y_sample = y[indices]
            else:
                X_sample = X
                y_sample = y

            # Train tree
            tree = DecisionTreeClassifier(
                max_depth=self.max_depth,
                min_samples_split=self.min_samples_split,
                min_samples_leaf=self.min_samples_leaf,
                max_features=self.max_features,
                random_state=self.random_state + i if self.random_state else None
            )
            tree.fit(X_sample, y_sample)
            self.trees.append(tree)

        # Compute feature importances
        self.feature_importances_ = np.mean(
            [tree.feature_importances_ for tree in self.trees], axis=0)

        return self

    def predict(self, X: np.ndarray) -> np.ndarray:
        # Majority voting
        predictions = np.array([tree.predict(X) for tree in self.trees])
        return np.apply_along_axis(lambda x: Counter(x).most_common(1)[0][0], axis=0, arr=predictions)

    def predict_proba(self, X: np.ndarray) -> np.ndarray:
        probas = np.array([tree.predict_proba(X) for tree in self.trees])
        return np.mean(probas, axis=0)


class GradientBoostingClassifier:
    """Gradient Boosting for classification."""

    def __init__(self, n_estimators: int = 100, learning_rate: float = 0.1,
                 max_depth: int = 3, min_samples_split: int = 2,
                 min_samples_leaf: int = 1, subsample: float = 1.0,
                 random_state: int = None):
        self.n_estimators = n_estimators
        self.learning_rate = learning_rate
        self.max_depth = max_depth
        self.min_samples_split = min_samples_split
        self.min_samples_leaf = min_samples_leaf
        self.subsample = subsample
        self.random_state = random_state

        self.trees = []
        self.init_pred = None

    def fit(self, X: np.ndarray, y: np.ndarray) -> 'GradientBoostingClassifier':
        if self.random_state is not None:
            np.random.seed(self.random_state)

        n_samples, n_features = X.shape
        self.n_classes = len(np.unique(y))

        # Initialize predictions with log-odds
        class_counts = np.bincount(y)
        self.init_pred = np.log(class_counts[1] / class_counts[0])

        # Initialize predictions
        y_pred = np.full(len(y), self.init_pred)

        self.trees = []

        for i in range(self.n_estimators):
            # Subsample
            if self.subsample < 1.0:
                n_subsample = int(len(X) * self.subsample)
                indices = np.random.choice(len(X), n_subsample, replace=False)
                X_sub = X[indices]
                y_sub = y[indices]
                y_pred_sub = y_pred[indices]
            else:
                X_sub = X
                y_sub = y
                y_pred_sub = y_pred

            # Compute pseudo-residuals (gradients)
            probas = 1 / (1 + np.exp(-y_pred_sub))
            residuals = y_sub - probas

            # Fit tree to residuals
            tree = DecisionTreeClassifier(
                max_depth=self.max_depth,
                min_samples_split=self.min_samples_split,
                min_samples_leaf=self.min_samples_leaf,
                random_state=self.random_state + i if self.random_state else None
            )
            tree.fit(X_sub, residuals)

            # Update predictions
            tree_preds = tree.predict(X)
            y_pred += self.learning_rate * tree_preds

            self.trees.append(tree)

        return self

    def predict_proba(self, X: np.ndarray) -> np.ndarray:
        y_pred = np.full(len(X), self.init_pred)

        for tree in self.trees:
            y_pred += self.learning_rate * tree.predict(X)

        probas = 1 / (1 + np.exp(-y_pred))
        return np.column_stack([1 - probas, probas])

    def predict(self, X: np.ndarray) -> np.ndarray:
        return (self.predict_proba(X)[:, 1] > 0.5).astype(int)


def demo_decision_tree():
    print("--- Decision Tree Classifier ---")

    # Load iris dataset
    iris = load_iris()
    X, y = iris.data, iris.target

    # Split
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

    # Train
    clf = DecisionTreeClassifier(criterion='gini', max_depth=3, random_state=42)
    clf.fit(X_train, y_train)

    # Predict
    y_pred = clf.predict(X_test)
    accuracy = np.mean(y_pred == y_test)
    print(f"Accuracy: {accuracy:.4f}")

    print("\nFeature importances:")
    for i, imp in enumerate(clf.feature_importances_):
        print(f"  Feature {i}: {imp:.4f}")

    print("\nTree structure:")
    clf.print_tree()


def demo_random_forest():
    print("\n--- Random Forest ---")

    # Generate synthetic data
    X, y = make_classification(n_samples=1000, n_features=20, n_informative=10,
                               n_redundant=5, n_classees=2, random_state=42)

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

    rf = RandomForestClassifier(n_estimators=50, max_depth=5, random_state=42)
    rf.fit(X_train, y_train)

    y_pred = rf.predict(X_test)
    accuracy = np.mean(y_pred == y_test)
    print(f"Accuracy: {accuracy:.4f}")

    print("\nFeature importances (top 10):")
    importances = rf.feature_importances_
    indices = np.argsort(importances)[::-1]
    for i in range(min(10, len(importances))):
        print(f"  Feature {indices[i]}: {importances[indices[i]]:.4f}")


def demo_gradient_boosting():
    print("\n--- Gradient Boosting ---")

    X, y = make_classification(n_samples=500, n_features=10, n_informative=5,
                               n_redundant=2, n_classes=2, random_state=42)

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

    gb = GradientBoostingClassifier(n_estimators=50, learning_rate=0.1, max_depth=3, random_state=42)
    gb.fit(X_train, y_train)

    y_pred = gb.predict(X_test)
    accuracy = np.mean(y_pred == y_test)
    print(f"Accuracy: {accuracy:.4f}")


def demo_comparison():
    print("\n--- Model Comparison ---")

    X, y = make_classification(n_samples=500, n_features=15, n_informative=8,
                               n_redundant=3, n_classes=2, random_state=42)

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

    models = {
        'Decision Tree': DecisionTreeClassifier(max_depth=5, random_state=42),
        'Random Forest': RandomForestClassifier(n_estimators=20, max_depth=5, random_state=42),
        'Gradient Boosting': GradientBoostingClassifier(n_estimators=30, learning_rate=0.1, max_depth=3, random_state=42),
    }

    for name, model in models.items():
        model.fit(X_train, y_train)
        y_pred = model.predict(X_test)
        accuracy = np.mean(y_pred == y_test)
        print(f"{name}: {accuracy:.4f}")


def demo_tree_visualization():
    print("\n--- Tree Structure ---")

    iris = load_iris()
    X, y = iris.data[:50], iris.target[:50]  # Binary classification

    clf = DecisionTreeClassifier(max_depth=2, random_state=42)
    clf.fit(X, y)

    print("Tree structure:")
    clf.print_tree()


def demo_feature_importance():
    print("\n--- Feature Importance Analysis ---")

    # Create data with known important features
    np.random.seed(42)
    n = 1000
    X = np.random.randn(n, 10)
    y = (2 * X[:, 0] + 1.5 * X[:, 2] - X[:, 5] + np.random.randn(n) > 0).astype(int)

    clf = DecisionTreeClassifier(max_depth=5, random_state=42)
    clf.fit(X, y)

    print("True important features: 0, 2, 5")
    print("Learned importances:")
    for i in range(10):
        print(f"  Feature {i}: {clf.feature_importances_[i]:.4f}")


def demo_pruning():
    print("\n--- Tree Pruning Effect ---")

    X, y = make_classification(n_samples=500, n_features=10, n_informative=5,
                               n_redundant=2, random_state=42)
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

    for max_depth in [None, 3, 5, 10]:
        clf = DecisionTreeClassifier(max_depth=max_depth, random_state=42)
        clf.fit(X_train, y_train)
        train_acc = np.mean(clf.predict(X_train) == y_train)
        test_acc = np.mean(clf.predict(X_test) == y_test)
        print(f"Max depth {max_depth}: Train={train_acc:.4f}, Test={test_acc:.4f}")


def main():
    print("=" * 60)
    print("DECISION TREE CLASSIFIER FROM SCRATCH")
    print("=" * 60)

    demo_decision_tree()
    demo_random_forest()
    demo_gradient_boosting()
    demo_comparison()
    demo_tree_visualization()
    demo_feature_importance()
    demo_pruning()

    # Interactive
    print("\n--- Interactive Mode ---")
    print("Try decision tree (or press Enter to skip):")
    try:
        while True:
            print("\nCommands:")
            print("  tree - train decision tree")
            print("  rf - train random forest")
            print("  gb - train gradient boosting")
            print("  x - exit")
            cmd = input("> ").strip()

            if cmd == 'tree':
                X, y = make_classification(n_samples=200, n_features=5, random_state=42)
                clf = DecisionTreeClassifier(max_depth=3, random_state=42)
                clf.fit(X, y)
                clf.print_tree()
            elif cmd == 'rf':
                demo_random_forest()
            elif cmd == 'gb':
                demo_gradient_boosting()
            elif cmd == 'x':
                break
    except (ValueError, KeyboardInterrupt, EOFError):
        print("\nSkipping interactive mode.")

    print("\n" + "=" * 60)
    print("Algorithm complete!")
    print("=" * 60)


if __name__ == "__main__":
    main()