# Program 72: Asyncio Event Loop

## Problem
Implement asynchronous programming using Python's asyncio library.

## Approach
**Asyncio** provides single-threaded concurrency using:
- **Coroutines**: Functions that can pause and resume
- **Event Loop**: Schedules and runs coroutines
- **Futures/Tasks**: Represent eventual results
- **Synchronization primitives**: Lock, Event, Condition, Semaphore

## Key Patterns
- `async/await` syntax
- `asyncio.gather()` for concurrent execution
- `asyncio.as_completed()` for streaming results
- `asyncio.Queue` for producer-consumer
- `run_in_executor()` for blocking code

## How to Run
```bash
python 08-concurrency/72-asyncio-event-loop/main.py
```

## Sample Output
```
=== ASYNCIO EVENT LOOP ===

--- asyncio.gather ---
Results: ['Task-1 completed after 0.5s', 'Task-2 completed after 0.3s', 'Task-3 completed after 0.4s']
Time: 0.50s (sequential would be 1.2s)

--- Semaphore (rate limiting) ---
  Task-0 started
  Task-1 started
  Task-0 finished
  Task-2 started
  Task-1 finished
  ...
```

## Try It Yourself
1. Implement async context managers
2. Add async generators
3. Create async HTTP client with aiohttp
4. Implement async database drivers