# Program 78: Distributed Lock with Redis (Redlock)

## Problem
Implement a distributed lock for coordination across multiple processes/machines.

## Approach
**Redlock Algorithm** (Redis-based):
1. Try to acquire lock on majority of Redis instances
2. Use unique token as lock value
3. Verify lock validity (time < TTL - drift)
4. Release with atomic Lua script

**Simpler Single-Redis Lock**:
- SET NX EX for acquisition
- Lua script for atomic release
- Lock extension support

## How to Run
```bash
python 08-concurrency/78-distributed-lock-redis/main.py
```

## Sample Output
```
=== DISTRIBUTED LOCK WITH REDIS (REDLOCK) ===

--- Redlock Algorithm ---
Acquired: True
Second acquire: False
Released
Third acquire: True

--- Distributed Task Queue ---
Enqueued 10 tasks: {'pending': 10, 'processing': 0}
  W0 processing task-0
  W1 processing task-1
```

## Try It Yourself
1. Implement Redlock with real redis-py
2. Add lock watchdog for auto-extension
3. Implement read-write distributed locks
4. Add fencing tokens for safety