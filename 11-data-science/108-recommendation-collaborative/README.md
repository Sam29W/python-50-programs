# Program 108: Recommendation System - Collaborative Filtering

## Problem
Implement collaborative filtering recommendation systems from scratch.

## Algorithms Implemented
- **User-based CF**: Find similar users, predict from their ratings
- **Item-based CF**: Find similar items, predict from user's history
- **Matrix Factorization (SGD)**: Latent factor model with SGD
- **SVD Recommender**: SVD-based matrix factorization
- **Implicit ALS**: For implicit feedback (clicks, views)
- **Hybrid Recommender**: Combine multiple models

## Evaluation Metrics
- RMSE, MAE
- Precision@K, Recall@K, NDCG@K, MAP@K
- Cold start handling with content-based filtering

## How to Run
```bash
python 11-data-science/108-recommendation-collaborative/main.py
```

## Sample Output
```
=== RECOMMENDATION SYSTEM - COLLABORATIVE FILTERING ===

--- User-Based Collaborative Filtering ---
Predicted rating for user 1, item 4: 4.23
Recommendations for user 1: [(4, 4.23), (5, 3.87)]
```

## Try It Yourself
1. Implement Bayesian Personalized Ranking (BPR)
2. Add factorization machines
3. Implement session-based recommendations
4. Add contextual recommendations