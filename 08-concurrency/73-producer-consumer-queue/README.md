# Program 73: Producer-Consumer Pattern

## Problem
Implement the classic producer-consumer concurrency pattern with thread-safe queues.

## Approach
**Producer-Consumer**: Producers generate data, consumers process it, communicating via a shared queue.
- **Queue.Queue**: Thread-safe, blocking operations
- **Condition Variables**: For custom bounded buffers
- **PriorityQueue**: For prioritized processing
- **Pipeline**: Chain multiple stages

## Variants Implemented
1. Basic (Python's queue.Queue)
2. Bounded Buffer (Condition variables)
3. Priority Queue
4. Monitored (with statistics)
5. Ring Buffer (SPSC, lock-free-ish)
6. Pipeline Pattern
6. Batch Processing

## How to Run
```bash
python 08-concurrency/73-producer-consumer-queue/main.py
```

## Sample Output
```
=== PRODUCER-CONSUMER PATTERN ===

--- Basic Producer-Consumer ---
  C1 got: item-0
  C2 got: item-1
  C1 got: item-2
Produced: 10, Consumed: 10

--- Priority Queue ---
Consuming in priority order:
  High priority task
  Urgent!
  Medium priority task
  Low priority task
  Another low
```

## Try It Yourself
1. Implement work-stealing queue
2. Add backpressure mechanisms
3. Create async version with asyncio.Queue
4. Implement distributed producer-consumer with Redis/RabbitMQ