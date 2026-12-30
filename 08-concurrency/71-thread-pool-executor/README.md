# Program 71: Thread Pool Executor

## Problem
Implement a thread pool for efficient concurrent task execution with a fixed number of worker threads.

## Approach
**Thread Pool**: Reuse a fixed number of threads to execute tasks from a queue.
- Workers pull tasks from shared queue
- Blocking queue provides natural synchronization
- Graceful shutdown with completion waiting

## Complexity
- **Task submission**: O(1) amortized
- **Task execution**: Depends on task
- **Space**: O(num_workers + queue_size)

## Python Standard Library
- `concurrent.futures.ThreadPoolExecutor` - production-ready
- `multiprocessing.pool.ThreadPool` - older API

## How to Run
```bash
python 08-concurrency/71-thread-pool-executor/main.py
```

## Sample Output
```
=== THREAD POOL EXECUTOR ===

--- Basic Thread Pool ---
Results: [416658333330, ...]
Stats: {'submitted': 10, 'completed': 10, 'failed': 0, 'pending': 0, 'workers': 4}

--- I/O-Bound Tasks ---
20 tasks with 0.1s delay each:
  Sequential would take: 2.0s
  Parallel took: 0.21s
  Speedup: 9.5x
```

## Try It Yourself
1. Implement priority-based task scheduling
2. Add task cancellation support
3. Implement work-stealing queue for better load balancing
4. Add thread pool with dynamic scaling