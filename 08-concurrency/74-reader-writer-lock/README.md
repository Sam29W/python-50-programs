# Program 74: Reader-Writer Lock

## Problem
Implement a lock that allows concurrent reads but exclusive writes.

## Approach
**Reader-Writer Lock**:
- Multiple readers can hold lock simultaneously
- Writers get exclusive access
- Writer preference (prevent starvation) or Fair (FIFO)
- Upgradable reads (read → write without releasing)

## Variants
1. **Writer-preference**: New readers wait if writer waiting
2. **Fair**: First-come-first-served
3. **Upgradable**: Read lock can upgrade to write lock
4. **StampedLock**: Optimistic reads (like Java)

## How to Run
```bash
python 08-concurrency/74-reader-writer-lock/main.py
```

## Sample Output
```
=== READER-WRITER LOCK ===

--- Basic Read-Write Lock ---
Operations: ['R1-read', 'R2-read', 'R1-read', 'R2-read', 'W1-write', ...]

--- Thread-Safe Cache ---
Cache operations completed in 0.156s
Cache contents: [('key1', 4), ('key2', 'computed')]
```

## Try It Yourself
1. Implement lock striping for higher concurrency
2. Add read-write lock with priority inheritance
3. Create async version for asyncio
4. Implement distributed reader-writer lock