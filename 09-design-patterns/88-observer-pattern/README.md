# Program 88: Observer Pattern

## Problem
Define a one-to-many dependency so that when one object changes state, all dependents are notified.

## Approach
**Observer Pattern**: Subject maintains list of observers. When state changes, notify all observers.
- Push model: subject sends data to observers
- Pull model: observers query subject for data
- Weak references prevent memory leaks

## How to Run
```bash
python 09-design-patterns/88-observer-pattern/main.py
```

## Sample Output
```
=== OBSERVER PATTERN ===

--- Stock Market Observer ---
📊 LOG: AAPL $150.00 -> $152.50 (+2.50)
📈 MA(3) for AAPL: $152.17
🚨 ALERT: AAPL rose above $155.00 (now $156.00)
```

## Try It Yourself
1. Implement observer with priority ordering
2. Add observer with async notification
3. Create observer with event filtering
4. Implement observer with dead letter queue