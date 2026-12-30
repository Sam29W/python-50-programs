# Program 86: Adapter Pattern

## Problem
Allow incompatible interfaces to work together.

## Approach
**Adapter**: Wraps an existing class (adaptee) to provide a different interface (target).
- **Class Adapter**: Uses multiple inheritance
- **Object Adapter**: Uses composition (preferred)

## How to Run
```bash
python 09-design-patterns/86-adapter-pattern/main.py
```

## Sample Output
```
=== ADAPTER PATTERN ===

--- Media Player Adapter ---
Playing audio:
Playing MP3 (VLC): song.mp3
Playing VLC: video.vlc
```

## Try It Yourself
1. Implement two-way adapter
2. Add pluggable adapter with runtime configuration
3. Create adapter for async/sync interfaces
4. Implement adapter with caching