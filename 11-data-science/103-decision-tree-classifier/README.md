# Program 103: Decision Tree Classifier from Scratch

## Problem
Implement decision tree classifier with entropy/Gini impurity, random forest, and gradient boosting.

## Approach
**Decision Tree**: Recursive partitioning using information gain.
**Random Forest**: Ensemble of decision trees with bootstrap sampling.
**Gradient Boosting**: Sequential ensemble fitting residuals.

## How to Run
```bash
python 11-data-science/103-decision-tree-classifier/main.py
```

## Sample Output
```
=== DECISION TREE CLASSIFIER FROM SCRATCH ===

--- Decision Tree Classifier ---
Accuracy: 0.9556

Feature importances:
  Feature 0: 0.3456
  Feature 1: 0.2345
  ...
```

## Try It Yourself
1. Implement gradient boosting for regression
2. Add XGBoost-style regularization
3. Implement LightGBM-style histogram-based splitting
4. Add SHAP values for feature importance