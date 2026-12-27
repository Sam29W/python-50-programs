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