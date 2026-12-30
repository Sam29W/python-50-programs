# Program 102: K-Means Clustering from Scratch

## Problem
Implement K-means and related clustering algorithms from scratch.

## Algorithms Implemented
- **K-Means**: Standard K-means with random and K-means++ initialization
- **K-Medoids**: More robust to outliers
- **DBSCAN**: Density-based clustering
- **Hierarchical/Agglomerative**: With single, complete, average, ward linkages
- **Evaluation**: Silhouette score, Adjusted Rand Index, Elbow method

## How to Run
```bash
python 11-data-science/102-k-means-clustering/main.py
```

## Sample Output
```
=== K-MEANS CLUSTERING FROM SCRATCH ===

--- Basic K-Means ---
Centroids:
[[ 2.1  3.2]
 [-1.5 -2.1]
 [ 0.3  4.1]
 [ 5.2 -1.2]]
Inertia: 234.5678
Iterations: 12
Converged: True
Silhouette score: 0.7234
```

## Try It Yourself
1. Implement K-means with cosine similarity
2. Add K-means for text clustering (TF-IDF)
3. Implement streaming K-means
4. Add distributed K-means (MapReduce)