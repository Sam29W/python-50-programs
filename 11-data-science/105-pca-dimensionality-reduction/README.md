# Program 105: PCA Dimensionality Reduction

## Problem
Implement Principal Component Analysis for dimensionality reduction from scratch.

## Approach
**PCA**: Find orthogonal components that maximize variance using SVD or eigendecomposition.
- SVD-based and eigendecomposition solvers
- Whitening transformation
- Incremental PCA for large datasets
- Kernel PCA for non-linear reduction

## How to Run
```bash
python 11-data-science/105-pca-dimensionality-reduction/main.py
```

## Sample Output
```
=== PCA DIMENSIONALITY REDUCTION ===

--- Basic PCA ---
Original shape: (150, 4)
Transformed shape: (150, 2)
Explained variance ratio: [0.7296 0.2285]
```

## Try It Yourself
1. Implement randomized SVD for large datasets
2. Add sparse PCA
3. Implement supervised PCA
4. Add robust PCA for outlier handling