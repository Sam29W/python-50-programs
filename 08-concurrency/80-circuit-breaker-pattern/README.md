# Program 80: Circuit Breaker Pattern

## Problem
Prevent cascading failures by stopping requests to failing services.

## Approach
**Circuit Breaker** with three states:
- **CLOSED**: Normal operation, count failures
- **OPEN**: Short-circuit, reject requests immediately
- **HALF_OPEN**: Allow test requests to check recovery

## Configuration
- `failure_threshold`: Failures before opening
- `success_threshold`: Successes in half-open before closing
- `timeout`: Time before attempting half-open

## How to Run
```bash
python 08-concurrency/80-circuit-breaker-pattern/main.py
```

## Sample Output
```
=== CIRCUIT BREAKER PATTERN ===

--- Basic Circuit Breaker ---
Calling unreliable service 10 times:
  Call 1: FALLBACK
  Call 2: FALLBACK
  Call 3: FALLBACK
  Call 4: ERROR - Circuit test-service is OPEN
  ...
```

## Try It Yourself
1. Add sliding window failure counting
2. Implement bulkhead pattern (separate thread pools)
3. Add adaptive timeout
4. Create distributed circuit breaker with etcd/Consul