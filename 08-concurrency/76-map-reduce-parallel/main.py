"""
Map-Reduce Parallel Processing

Map-Reduce is a programming model for processing large datasets in parallel.
Map: transform input into key-value pairs
Reduce: aggregate values by key
"""

import threading
import time
import random
from typing import List, Dict, Any, Callable, Iterable, Tuple
from collections import defaultdict
from dataclasses import dataclass
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor
import json


@dataclass
class MapReduceResult:
    """Result of Map-Reduce operation."""
    output: Dict[Any, Any]
    map_time: float
    reduce_time: float
    total_time: float


class MapReduce:
    """
    Simple Map-Reduce implementation using thread pool.
    """

    def __init__(self, num_workers: int = 4):
        self.num_workers = num_workers
        self.executor = ThreadPoolExecutor(max_workers=num_workers)

    def map(self, func: Callable, data: List[Any]) -> List[Tuple[Any, Any]]:
        """Parallel map phase."""
        futures = [self.executor.submit(func, item) for item in data]
        results = []
        for f in futures:
            results.extend(f.result())
        return results

    def reduce(self, func: Callable, mapped_data: List[Tuple[Any, Any]]) -> Dict[Any, Any]:
        """Parallel reduce phase."""
        # Group by key
        grouped = defaultdict(list)
        for k, v in mapped_data:
            grouped[k].append(v)

        # Reduce each group in parallel
        futures = {
            self.executor.submit(func, k, v): k
            for k, v in grouped.items()
        }

        result = {}
        for f in futures:
            k = futures[f]
            result[k] = f.result()
        return result

    def execute(self, map_func: Callable, reduce_func: Callable, data: List[Any]) -> MapReduceResult:
        """Full Map-Reduce execution."""
        start = time.time()

        # Map phase
        map_start = time.time()
        mapped = self.map(map_func, data)
        map_time = time.time() - map_start

        # Reduce phase
        reduce_start = time.time()
        reduced = self.reduce(reduce_func, mapped)
        reduce_time = time.time() - reduce_start

        total_time = time.time() - start

        return MapReduceResult(reduced, map_time, reduce_time, total_time)

    def shutdown(self):
        self.executor.shutdown()


# Example Map-Reduce jobs

def word_count_map(text: str) -> List[Tuple[str, int]]:
    """Map: split text into words, emit (word, 1)."""
    words = text.lower().split()
    return [(word.strip('.,!?;:"()[]'), 1) for word in words if word]


def word_count_reduce(word: str, counts: List[int]) -> int:
    """Reduce: sum counts for each word."""
    return sum(counts)


def inverted_index_map(doc: Tuple[str, str]) -> List[Tuple[str, str]]:
    """Map: emit (word, doc_id) for each word in document."""
    doc_id, text = doc
    words = set(text.lower().split())
    return [(word.strip('.,!?;:"()[]'), doc_id) for word in words if word]


def inverted_index_reduce(word: str, doc_ids: List[str]) -> List[str]:
    """Reduce: collect unique document IDs for each word."""
    return sorted(set(doc_ids))


def log_analysis_map(log_line: str) -> List[Tuple[str, int]]:
    """Map: extract (level, 1) from log lines."""
    import re
    match = re.search(r'\b(ERROR|WARN|INFO|DEBUG)\b', log_line)
    if match:
        return [(match.group(1), 1)]
    return []


def log_analysis_reduce(level: str, counts: List[int]) -> int:
    """Reduce: count occurrences of each log level."""
    return sum(counts)


def temperature_map(reading: Tuple[str, float]) -> List[Tuple[str, Tuple[float, int]]]:
    """Map: (location, (temp, count))."""
    location, temp = reading
    return [(location, (temp, 1))]


def temperature_reduce(location: str, temps: List[Tuple[float, int]]) -> Dict[str, float]:
    """Reduce: compute min, max, avg temperature."""
    values = [t for t, c in temps for _ in range(c)]
    return {
        'min': min(values),
        'max': max(values),
        'avg': sum(values) / len(values),
        'count': len(values)
    }


# Streaming Map-Reduce for large datasets
class StreamingMapReduce:
    """
    Map-Reduce for datasets that don't fit in memory.
    Processes data in chunks.
    """

    def __init__(self, num_workers: int = 4, chunk_size: int = 1000):
        self.num_workers = num_workers
        self.chunk_size = chunk_size
        self.executor = ThreadPoolExecutor(max_workers=num_workers)

    def process_stream(self,
                       map_func: Callable,
                       reduce_func: Callable,
                       data_iter: Iterable[Any]) -> Dict[Any, Any]:
        """Process data stream in chunks."""
        chunk = []
        partial_results = defaultdict(list)

        def process_chunk(chunk_data):
            mapped = []
            for item in chunk_data:
                mapped.extend(map_func(item))

            # Local reduce
            local = defaultdict(list)
            for k, v in mapped:
                local[k].append(v)

            reduced = {}
            for k, vs in local.items():
                reduced[k] = reduce_func(k, vs)
            return reduced

        futures = []

        for item in data_iter:
            chunk.append(item)
            if len(chunk) >= self.chunk_size:
                futures.append(self.executor.submit(process_chunk, chunk))
                chunk = []

        # Process remaining
        if chunk:
            futures.append(self.executor.submit(process_chunk, chunk))

        # Combine results
        for f in futures:
            for k, v in f.result().items():
                partial_results[k].append(v)

        # Final reduce
        final = {}
        for k, vs in partial_results.items():
            final[k] = reduce_func(k, vs)

        return final

    def shutdown(self):
        self.executor.shutdown()


# Distributed-style Map-Reduce simulation
class DistributedMapReduce:
    """
    Simulates distributed Map-Reduce with multiple nodes.
    """

    def __init__(self, num_mappers: int = 4, num_reducers: int = 4):
        self.num_mappers = num_mappers
        self.num_reducers = num_reducers

    def partition(self, key: Any, num_partitions: int) -> int:
        """Partition function for shuffle."""
        return hash(key) % num_partitions

    def execute(self,
                map_func: Callable,
                reduce_func: Callable,
                data: List[Any]) -> Dict[Any, Any]:

        # Phase 1: Map (parallel)
        print(f"  Mapping with {self.num_mappers} mappers...")
        chunk_size = (len(data) + self.num_mappers - 1) // self.num_mappers
        map_futures = []

        with ThreadPoolExecutor(max_workers=self.num_mappers) as executor:
            for i in range(self.num_mappers):
                start = i * chunk_size
                end = min(start + chunk_size, len(data))
                chunk = data[start:end]
                if chunk:
                    map_futures.append(executor.submit(self._map_worker, map_func, chunk))

            # Collect map outputs
            map_outputs = []
            for f in map_futures:
                map_outputs.extend(f.result())

        # Phase 2: Shuffle (partition by key)
        print(f"  Shuffling to {self.num_reducers} reducers...")
        partitions = [[] for _ in range(self.num_reducers)]
        for k, v in map_outputs:
            p = self.partition(k, self.num_reducers)
            partitions[p].append((k, v))

        # Phase 3: Reduce (parallel)
        print(f"  Reducing...")
        reduce_futures = []

        with ThreadPoolExecutor(max_workers=self.num_reducers) as executor:
            for i in range(self.num_reducers):
                if partitions[i]:
                    reduce_futures.append(
                        executor.submit(self._reduce_worker, reduce_func, partitions[i])
                    )

            # Combine results
            result = {}
            for f in reduce_futures:
                result.update(f.result())

        return result

    def _map_worker(self, map_func: Callable, chunk: List[Any]) -> List[Tuple[Any, Any]]:
        results = []
        for item in chunk:
            results.extend(map_func(item))
        return results

    def _reduce_worker(self, reduce_func: Callable, items: List[Tuple[Any, Any]]) -> Dict[Any, Any]:
        grouped = defaultdict(list)
        for k, v in items:
            grouped[k].append(v)

        result = {}
        for k, vs in grouped.items():
            result[k] = reduce_func(k, vs)
        return result


def demo_word_count():
    print("--- Word Count ---")
    documents = [
        "Hello world hello python",
        "Python is great python is fast",
        "Hello python world",
        "Map reduce is powerful",
        "Python map reduce hello",
    ] * 20  # 100 documents

    mr = MapReduce(num_workers=4)
    result = mr.execute(word_count_map, word_count_reduce, documents)
    mr.shutdown()

    # Show top 10
    sorted_words = sorted(result.items(), key=lambda x: x[1], reverse=True)
    print(f"Top 10 words: {sorted_words[:10]}")


def demo_inverted_index():
    print("\n--- Inverted Index ---")
    docs = [
        ("doc1", "python programming language"),
        ("doc2", "java programming language"),
        ("doc3", "python data science"),
        ("doc4", "machine learning python"),
        ("doc5", "java spring framework"),
    ] * 10

    mr = MapReduce(num_workers=4)
    result = mr.execute(inverted_index_map, inverted_index_reduce, docs)
    mr.shutdown()

    for word, docs_list in sorted(result.items()):
        print(f"  {word}: {docs_list}")


def demo_log_analysis():
    print("\n--- Log Analysis ---")
    import random
    levels = ['INFO', 'WARN', 'ERROR', 'DEBUG']
    logs = [f"[{random.choice(levels)}] Something happened" for _ in range(10000)]

    mr = MapReduce(num_workers=4)
    result = mr.execute(log_analysis_map, log_analysis_reduce, logs)
    mr.shutdown()

    print(f"Log level counts: {result}")


def demo_temperature():
    print("\n--- Temperature Statistics ---")
    locations = ['NYC', 'LA', 'Chicago', 'Houston', 'Phoenix']
    readings = [(random.choice(locations), random.uniform(-10, 40)) for _ in range(5000)]

    mr = MapReduce(num_workers=4)
    result = mr.execute(temperature_map, temperature_reduce, readings)
    mr.shutdown()

    for loc, stats in sorted(result.items()):
        print(f"  {loc}: min={stats['min']:.1f}, max={stats['max']:.1f}, avg={stats['avg']:.1f}, n={stats['count']}")


def demo_streaming():
    print("\n--- Streaming Map-Reduce ---")

    def generate_logs(n):
        import random
        levels = ['INFO', 'WARN', 'ERROR', 'DEBUG']
        for _ in range(n):
            yield f"[{random.choice(levels)}] Log message"

    smr = StreamingMapReduce(num_workers=4, chunk_size=500)
    result = smr.process_stream(log_analysis_map, log_analysis_reduce, generate_logs(20000))
    smr.shutdown()

    print(f"Streaming result: {result}")


def demo_distributed():
    print("\n--- Distributed Map-Reduce Simulation ---")

    data = list(range(10000))

    # Simple map-reduce: square and sum by parity
    def map_func(x):
        return [(x % 2, x * x)]

    def reduce_func(key, values):
        return sum(values)

    dmr = DistributedMapReduce(num_mappers=4, num_reducers=2)
    result = dmr.execute(map_func, reduce_func, data)

    print(f"Sum of squares by parity: {result}")
    print(f"  Even: {result.get(0, 0)}")
    print(f"  Odd: {result.get(1, 0)}")


def demo_large_scale():
    print("\n--- Large Scale Word Count ---")
    # Generate larger dataset
    import random
    words = ['apple', 'banana', 'cherry', 'date', 'elderberry', 'fig', 'grape']
    documents = [' '.join(random.choices(words, k=random.randint(10, 100))) for _ in range(1000)]

    mr = MapReduce(num_workers=8)
    start = time.time()
    result = mr.execute(word_count_map, word_count_reduce, documents)
    elapsed = time.time() - start
    mr.shutdown()

    print(f"Processed 1000 docs in {elapsed:.2f}s")
    print(f"Unique words: {len(result)}")
    print(f"Total words: {sum(result.values())}")


def main():
    print("=" * 60)
    print("MAP-REDUCE PARALLEL PROCESSING")
    print("=" * 60)

    demo_word_count()
    demo_inverted_index()
    demo_log_analysis()
    demo_temperature()
    demo_streaming()
    demo_distributed()
    demo_large_scale()

    # Interactive
    print("\n--- Interactive Mode ---")
    print("Try Map-Reduce (or press Enter to skip):")
    try:
        mr = MapReduce(num_workers=4)

        while True:
            print("\nCommands:")
            print("  wc text - word count")
            print("  idx doc_id text - add to inverted index")
            print("  stats - show stats")
            print("  x - exit")
            cmd = input("> ").strip().split()

            if not cmd: continue
            if cmd[0] == 'wc':
                text = ' '.join(cmd[1:]) if len(cmd) > 1 else "hello world hello"
                result = mr.execute(word_count_map, word_count_reduce, [text])
                print(f"Word count: {result}")
            elif cmd[0] == 'idx':
                if len(cmd) >= 3:
                    doc_id, text = cmd[1], ' '.join(cmd[2:])
                    # Simple demo
                    mapped = inverted_index_map((doc_id, text))
                    print(f"Mapped: {mapped}")
            elif cmd[0] == 'x':
                mr.shutdown()
                break
    except (ValueError, KeyboardInterrupt, EOFError):
        print("\nSkipping interactive mode.")

    print("\n" + "=" * 60)
    print("Algorithm complete!")
    print("=" * 60)


if __name__ == "__main__":
    main()