# Program 75: Dining Philosophers Problem

## Problem
Five philosophers share five forks. Each needs two forks to eat. Avoid deadlock and starvation.

## Solutions
1. **Resource Hierarchy**: Always acquire lower-numbered fork first
2. **Waiter/Arbitrator**: Semaphore limits concurrent eaters to n-1
3. **Monitor/Condition Variables**: Dijkstra's solution with condition checking
4. **Chandy-Misra**: Distributed algorithm with dirty/clean forks

## Deadlock Conditions (Coffman)
1. Mutual Exclusion
2. Hold and Wait
3. No Preemption
4. Circular Wait

## Solutions Break One Condition
- Hierarchy: breaks circular wait
- Waiter: breaks hold and wait
- Monitor: breaks circular wait

## How to Run
```bash
python 08-concurrency/75-dining-philosophers/main.py
```

## Sample Output
```
=== DINING PHILOSOPHERS PROBLEM ---

--- Resource Hierarchy ---
Meals eaten: [12, 11, 13, 10, 12] (total: 58)
Distribution: 3 diff

--- Waiter/Arbitrator ---
Meals eaten: [10, 12, 11, 13, 10] (total: 56)
```

## Try It Yourself
1. Implement asymmetric solution (even/odd philosophers)
2. Add starvation detection
3. Implement with STM (Software Transactional Memory)
4. Create visualization of fork states