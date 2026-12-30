# Program 66: B-Tree - Database Index Structure

## Problem
Implement a B-tree for efficient disk-based storage and retrieval.

## Approach
**B-Tree** with minimum degree t:
- Each node: t-1 to 2t-1 keys (except root)
- Internal nodes: t to 2t children
- All leaves at same level
- Operations: Split, merge, borrow for balancing

## Complexity
- **Search/Insert/Delete**: O(log_t n) disk accesses
- **Height**: O(log_t n)
- **Space**: O(n)

## Applications
- Database indexes (MySQL, PostgreSQL)
- File systems (NTFS, ext4)
- Key-value stores

## How to Run
```bash
python 07-advanced-data-structures/66-b-tree-database-index/main.py
```

## Sample Output
```
=== B-TREE - DATABASE INDEX STRUCTURE ===

--- Example 1: Basic B-Tree (t=3) ---
Inserting: [10, 20, 5, 6, 12, 30, 7, 17]
Inorder: [(5, 'val_5'), (6, 'val_6'), (7, 'val_7'), (10, 'val_10'), (12, 'val_12'), (17, 'val_17'), (20, 'val_20'), (30, 'val_30')]
Size: 8, Height: 1, Valid: True
```

## Try It Yourself
1. Implement B+ tree (all data in leaves, linked leaves)
2. Add prefix compression for strings
3. Implement B-tree with variable-length keys
4. Add bulk loading (bottom-up construction)