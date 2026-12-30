# Program 76: Map-Reduce Parallel Processing

## Problem
Implement the Map-Reduce programming model for parallel data processing.

## Approach
**Map-Reduce Model**:
1. **Map**: Transform input into key-value pairs (parallel)
2. **Shuffle**: Group values by key
3. **Reduce**: Aggregate values for each key (parallel)

## Variants Implemented
1. Basic in-memory MapReduce
2. Streaming (chunked processing for large data)
3. Distributed simulation (mappers + reducers)

## Complexity
- **Map**: O(n) parallel
- **Shuffle**: O(n) network/disk
- **Reduce**: O(n) parallel

## How to Run
```bash
python 08-concurrency/76-map-reduce-parallel/main.py
```

## Sample Output
```
=== MAP-REDUCE PARALLEL PROCESSING ===

--- Word Count ---
Top 10 words: [('python', 40), ('hello', 30), ('world', 20), ...]

--- Inverted Index ---
  data: ['doc1', 'doc3', 'doc4']
  language: ['doc1', 'doc2']
  programming: ['doc1', 'doc2']
```

## Try It Yourself
1. Implement combiner optimization
2. Add fault tolerance with checkpointing
3. Create Hadoop/Spark compatible version
4. Implement custom partitioners