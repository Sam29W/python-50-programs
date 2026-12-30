# Program 79: Rate Limiter - Token Bucket

## Problem
Implement rate limiting algorithms for controlling request rates.

## Algorithms
1. **Token Bucket**: Allows bursts, smooths to average rate
2. **Sliding Window**: Precise request counting in time window
3. **Leaky Bucket**: Fixed output rate, queues excess
4. **Hierarchical Token Bucket**: Parent/child for traffic shaping

## How to Run
```bash
python 08-concurrency/79-rate-limiter-token-bucket/main.py
```

## Sample Output
```
=== RATE LIMITER - TOKEN BUCKET ===

--- Token Bucket ---
Burst consumption:
  Request 1: Allowed (tokens: 9.0)
  ...
  Request 11: Denied (tokens: 0.0)
```

## Try It Yourself
1. Implement GCRA (Generic Cell Rate Algorithm)
2. Add distributed rate limiting with Redis
3. Create adaptive rate limiter
4. Implement priority-based rate limiting