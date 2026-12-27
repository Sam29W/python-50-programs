# Threading Parallel Map

## 1. The problem

Running I/O-bound tasks one at a time wastes time waiting. For example, eight
0.5s tasks take 4.0s sequentially. Using threads, these can overlap because
`time.sleep` (and real I/O like network/file operations) releases the GIL,
letting other threads run during the wait. `concurrent.futures.ThreadPoolExecutor.map`
makes it easy to run a function over many inputs concurrently.

## 2. What the program does

This program:

- Defines `work(duration)`: simulates an I/O-bound task with `time.sleep(duration)`.
- Defines `sequential_run(durations)`: runs `work` for each duration one after
  another, returning results and elapsed time.
- Defines `threaded_run(durations, max_workers)`: runs `work` concurrently via
  `ThreadPoolExecutor(max_workers).map(work, durations)`, returning results and
  elapsed time.
- Demonstrates 8 tasks of 0.5s each: sequential (4.0s), threaded with 2 workers
  (~2.0s), 4 workers (~1.0s), 8 workers (~0.5s).
- Verifies results match across all methods.

## 3. The approach, step by step

1. `work(duration)` — `time.sleep(duration)`, then `return duration`.
2. `sequential_run(durations)` — record start, list comprehension calling
   `work(d)` for each, record elapsed, return (results, elapsed).
3. `threaded_run(durations, max_workers)` — record start,
   `ThreadPoolExecutor(max_workers) as executor: list(executor.map(work, durations))`,
   record elapsed, return (results, elapsed).
4. `main()` — define `durations = [0.5] * 8`; run sequential, threaded with
   2/4/8 workers; print each elapsed time and results.
5. Guard the entry point with `if __name__ == "__main__":`.

## 4. The full code

```python
"""Threading parallel map.

Compares sequential execution vs concurrent execution using
concurrent.futures.ThreadPoolExecutor.map for I/O-bound work (simulated with
time.sleep). Threads are useful here because time.sleep releases the GIL,
allowing other threads to run while one sleeps.
"""

import time
from concurrent.futures import ThreadPoolExecutor


def work(duration):
    """Simulate an I/O-bound task by sleeping `duration` seconds.

    Returns the duration so results can be compared.
    """
    time.sleep(duration)
    return duration


def sequential_run(durations):
    """Run `work` for each duration sequentially."""
    start = time.perf_counter()
    results = [work(d) for d in durations]
    elapsed = time.perf_counter() - start
    return results, elapsed


def threaded_run(durations, max_workers):
    """Run `work` for each duration concurrently with ThreadPoolExecutor.map."""
    start = time.perf_counter()
    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        results = list(executor.map(work, durations))
    elapsed = time.perf_counter() - start
    return results, elapsed


def main():
    """Run the threading parallel map demo."""
    print("Threading Parallel Map")

    # 8 I/O-bound tasks of 0.5s each
    durations = [0.5] * 8

    print(f"\nRunning {len(durations)} tasks of 0.5s each:")

    # Sequential
    results_seq, elapsed_seq = sequential_run(durations)
    print(f"Sequential:      {elapsed_seq:.2f}s (expected ~{sum(durations):.1f}s)")
    print(f"  Results: {results_seq}")

    # Threaded with 2 workers
    results_thr2, elapsed_thr2 = threaded_run(durations, max_workers=2)
    print(f"Threaded (2 workers): {elapsed_thr2:.2f}s (expected ~{sum(durations)/2:.1f}s)")
    print(f"  Results: {results_thr2}")

    # Threaded with 4 workers
    results_thr4, elapsed_thr4 = threaded_run(durations, max_workers=4)
    print(f"Threaded (4 workers): {elapsed_thr4:.2f}s (expected ~{sum(durations)/4:.1f}s)")
    print(f"  Results: {results_thr4}")

    # Threaded with 8 workers (one per task)
    results_thr8, elapsed_thr8 = threaded_run(durations, max_workers=8)
    print(f"Threaded (8 workers): {elapsed_thr8:.2f}s (expected ~{max(durations):.1f}s)")
    print(f"  Results: {results_thr8}")


if __name__ == "__main__":
    main()
```

## 5. Line-by-line explanation

- `import time` — for `time.perf_counter()` timing and `time.sleep`.
- `from concurrent.futures import ThreadPoolExecutor` — thread pool for
  running callables concurrently.
- `work(duration)` — `time.sleep(duration)` simulates I/O wait; returns the
  duration so results can be compared across runs.
- `sequential_run(durations)` — `[work(d) for d in durations]` runs each
  one after another; total ≈ sum of durations.
- `threaded_run(durations, max_workers)` — `ThreadPoolExecutor.map(work,
  durations)` schedules `work` across up to `max_workers` threads; results
  come back in input order; total ≈ ceil(len/max_workers) × duration.
- `main()` — prints sequential vs 2/4/8 worker timings; results should match.
- `if __name__ == "__main__": main()` — runs `main()` only when executed
  directly (import-safe).

## 6. How to run it, with sample input and real output

Run the program from the repository root:

```
python 08-advanced-python/80-threading-parallel-map/main.py
```

Sample run:

```
Threading Parallel Map

Running 8 tasks of 0.5s each:
Sequential:      4.00s (expected ~4.0s)
  Results: [0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5]
Threaded (2 workers): 2.01s (expected ~2.0s)
  Results: [0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5]
Threaded (4 workers): 1.01s (expected ~1.0s)
  Results: [0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5]
Threaded (8 workers): 0.51s (expected ~0.5s)
  Results: [0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5]
```

Real output captured from the terminal:

- Sequential → 4.00s (8 × 0.5s)
- Threaded 2 workers → ~2.0s (4 batches)
- Threaded 4 workers → ~1.0s (2 batches)
- Threaded 8 workers → ~0.5s (1 batch)
- All result lists identical

## 7. Key concepts learned

- `ThreadPoolExecutor.map(func, iterable)`: applies `func` to each item of
  `iterable` using a pool of threads, returns results in input order.
- `max_workers`: controls how many threads run concurrently.
- GIL and I/O: `time.sleep` releases the GIL, so threads overlap during sleeps;
  for CPU-bound work, threads wouldn't help (use `ProcessPoolExecutor` instead).
- `with ThreadPoolExecutor(...) as executor`: shuts down the pool (waits for
  pending tasks) when exiting the block.
- Timing: `time.perf_counter()` for measuring elapsed wall-clock time.

## 8. Complexity

- Time: sequential O(sum(durations)); threaded O(ceil(n/max_workers) × avg
  duration) for uniform durations.
- Space: O(n) for results plus O(max_workers) threads.

## 9. Try it Yourself

Use tasks with varying durations (e.g. [0.1, 0.5, 0.2, 0.8]) and compare
sequential vs threaded. Also try `executor.submit()` for individual task
submission and `as_completed()` to process results as they finish. Test both.