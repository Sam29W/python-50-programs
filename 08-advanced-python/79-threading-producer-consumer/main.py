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