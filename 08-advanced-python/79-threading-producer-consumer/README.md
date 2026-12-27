# Threading Producer-Consumer

## 1. The problem

In a producer-consumer pattern, one or more producer threads create work
items and one or more consumer threads process them. A thread-safe queue
decouples producers from consumers: producers add items without waiting for
consumers, and consumers block until items are available. This is useful for
decoupling fast producers from slow consumers, buffering bursts of work, and
parallelizing I/O-bound processing.

## 2. What the program does

This program:

- Defines `producer(q, num_items, num_consumers, delay)`: puts `num_items`
  items on a `queue.Queue`, then puts one `None` sentinel per consumer to
  signal shutdown.
- Defines `consumer(q, consumer_id, delay)`: repeatedly `q.get()`s items,
  processes them, calls `q.task_done()`, and stops when it receives `None`.
- Uses `queue.Queue` which is thread-safe (locks internally) and supports
  `q.join()` to wait until all enqueued items are processed.
- Spawns one producer thread and two consumer threads.
- Uses `q.join()` to block the main thread until everything is processed,
  then joins all threads.
- Demonstrates items being distributed across both consumers.

## 3. The approach, step by step

1. `producer(q, num_items, num_consumers, delay)`:
   - Loop `i` from 0 to `num_items-1`: `q.put(f"item-{i}")`, sleep `delay`.
   - Put `None` on the queue once per consumer (so every consumer eventually
     gets a sentinel).
2. `consumer(q, consumer_id, delay)`:
   - Loop: `item = q.get()`; if `item is None`, print shutdown, `q.task_done()`,
     break; otherwise process, sleep `delay`, `q.task_done()`, count it.
3. `main()`:
   - Create `q = queue.Queue()`.
   - Create and start two consumer threads and one producer thread.
   - `q.join()` blocks until all items (and sentinels) are marked done.
   - `join()` each thread.
   - Print completion message.
4. Guard the entry point with `if __name__ == "__main__":`.

## 4. The full code

```python
"""Threading producer-consumer.

Demonstrates a producer thread that adds items to a thread-safe
queue.Queue and consumer threads that remove and process them. Uses a
sentinel value (None) to signal consumers to shut down, and queue.join()
to wait until all items are processed.
"""

import queue
import threading
import time


def producer(q, num_items, num_consumers, delay=0.1):
    """Produce `num_items` items and put them on the queue, then a sentinel per consumer."""
    for i in range(num_items):
        item = f"item-{i}"
        q.put(item)
        print(f"[producer] produced {item}")
        time.sleep(delay)
    # Signal each consumer to stop with its own sentinel
    for _ in range(num_consumers):
        q.put(None)
    print(f"[producer] done producing, sent {num_consumers} sentinel(s)")


def consumer(q, consumer_id, delay=0.15):
    """Consume items from the queue until the sentinel (None) is received."""
    processed = 0
    while True:
        item = q.get()
        if item is None:
            # Sentinel: no more items, shut down
            print(f"[consumer-{consumer_id}] received sentinel, shutting down")
            q.task_done()
            break
        print(f"[consumer-{consumer_id}] processing {item}")
        time.sleep(delay)
        q.task_done()
        processed += 1
    print(f"[consumer-{consumer_id}] processed {processed} item(s)")
    return processed


def main():
    """Run the producer-consumer demo."""
    print("Threading Producer-Consumer")
    q = queue.Queue()

    num_items = 6
    num_consumers = 2
    producer_thread = threading.Thread(target=producer, args=(q, num_items, num_consumers, 0.1))
    consumer1 = threading.Thread(target=consumer, args=(q, 1, 0.15))
    consumer2 = threading.Thread(target=consumer, args=(q, 2, 0.15))

    # Start consumers first so they're ready
    consumer1.start()
    consumer2.start()
    producer_thread.start()

    # Wait for all items (and sentinels) to be processed
    q.join()

    # Wait for threads to finish
    producer_thread.join()
    consumer1.join()
    consumer2.join()

    print("\nAll items processed. Producer-consumer demo complete.")


if __name__ == "__main__":
    main()
```

## 5. Line-by-line explanation

- `import queue` — provides `queue.Queue`, a thread-safe FIFO queue.
- `import threading` — provides `Thread` for creating threads.
- `import time` — for `time.sleep(delay)` to simulate work.
- `producer(q, num_items, num_consumers, delay)` — puts `num_items` items on
  the queue with a delay between each, then puts one `None` sentinel per
  consumer so all consumers can shut down.
- `consumer(q, consumer_id, delay)` — loops `q.get()`; on `None` prints
  shutdown and breaks; otherwise processes the item, calls `q.task_done()`,
  and counts it.
- `q.task_done()` — tells the queue that a previously enqueued task is
  complete; required for `q.join()` to unblock.
- `q.join()` — blocks until all items put on the queue have been marked done
  via `task_done()`.
- `threading.Thread(target=..., args=...)` — creates a thread; `.start()`
  begins execution; `.join()` waits for it to finish.
- `main()` — creates queue, threads, starts consumers then producer, joins
  queue and threads.
- `if __name__ == "__main__": main()` — runs `main()` only when executed
  directly (import-safe).

## 6. How to run it, with sample input and real output

Run the program from the repository root:

```
python 08-advanced-python/79-threading-producer-consumer/main.py
```

Sample run:

```
Threading Producer-Consumer
[producer] produced item-0
[consumer-1] processing item-0
[producer] produced item-1
[consumer-2] processing item-1
[producer] produced item-2
[consumer-1] processing item-2
[producer] produced item-3
[consumer-2] processing item-3
[producer] produced item-4
[consumer-1] processing item-4
[producer] produced item-5
[consumer-2] processing item-5
[producer] done producing, sent 2 sentinel(s)
[consumer-1] received sentinel, shutting down
[consumer-1] processed 3 item(s)
[consumer-2] received sentinel, shutting down
[consumer-2] processed 3 item(s)

All items processed. Producer-consumer demo complete.
```

Real output captured from the terminal:

- Producer and two consumers interleave naturally (order varies by scheduling)
- Each consumer processes 3 of 6 items
- Sentinels shut down both consumers cleanly
- `q.join()` ensures main waits for all processing before exiting

## 7. Key concepts learned

- `queue.Queue`: thread-safe FIFO queue; `put()` blocks if full (unbounded
  here so never blocks), `get()` blocks if empty.
- Producer-consumer pattern: decouples work creation from work processing.
- Sentinel value: a special item (`None`) that tells consumers to exit their
  loop — one sentinel per consumer ensures all shut down.
- `q.task_done()` / `q.join()`: coordinate completion so the main thread
  knows when all work is done.
- GIL: threads run concurrently but only one executes Python bytecode at a
  time; still useful for I/O-bound work (the sleeps here simulate I/O).

## 8. Complexity

- Time: O(num_items / num_consumers) wall-clock with ideal load balancing
  (plus producer delay).
- Space: O(num_items) for items sitting in the queue.

## 9. Try it Yourself

Add a third consumer and observe load distribution. Also add a `maxsize` to
the queue and watch the producer block when the queue is full (backpressure).
Test both.