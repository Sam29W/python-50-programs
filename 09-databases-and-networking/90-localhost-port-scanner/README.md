# Localhost Port Scanner

## 1. The problem

A port scanner checks which TCP ports on a host are accepting connections.
Scanning your own localhost is a safe, educational way to learn about socket
connections and concurrency without touching any external network. This
program scans ports 1–1024 on `127.0.0.1` using `socket.connect_ex` with a
short timeout and a `ThreadPoolExecutor` for concurrent scanning.

## 2. What the program does

This program:

- Defines `is_port_open(port)`: returns True if `port` is open on localhost
  using `socket.connect_ex((HOST, port)) == 0` with a 0.5s timeout.
- Defines `scan_ports(start_port, end_port, max_workers=50)`: scans all ports
  in the range concurrently using `ThreadPoolExecutor` and `as_completed`;
  returns a sorted list of open ports.
- `main()` scans ports 1–1024 on localhost and prints the open ports (or
  "None found" if none).
- All scanning is restricted to localhost (`127.0.0.1`).

## 3. The approach, step by step

1. `is_port_open(port)` — create `socket(AF_INET, SOCK_STREAM)`, set a 0.5s
   timeout, `connect_ex((HOST, port))`; return True if the result is 0
   (success), False otherwise. The `with` statement closes the socket.
2. `scan_ports(start_port, end_port, max_workers)` — submit
   `is_port_open(port)` for each port in the range to a
   `ThreadPoolExecutor`; as each completes (`as_completed`), collect open
   ports; return `sorted(open_ports)`.
3. `main()` — define `start_port = 1`, `end_port = 1024`, call
   `scan_ports(..., max_workers=100)`, print the count and list of open
   ports, or "None found" if the list is empty.
4. Guard the entry point with `if __name__ == "__main__":`.

## 4. The full code

```python
"""Localhost port scanner.

Scans a range of TCP ports on localhost (127.0.0.1) and reports which are
open. Uses socket.connect_ex with a short timeout for each port, and a
threading.ThreadPoolExecutor to scan concurrently. All scanning is restricted
to localhost.
"""

import socket
from concurrent.futures import ThreadPoolExecutor, as_completed

HOST = "127.0.0.1"
TIMEOUT = 0.5  # seconds per port


def is_port_open(port):
    """Return True if `port` is open on localhost."""
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.settimeout(TIMEOUT)
        return s.connect_ex((HOST, port)) == 0


def scan_ports(start_port, end_port, max_workers=50):
    """Scan ports from start_port to end_port (inclusive) on localhost.

    Returns a sorted list of open port numbers.
    """
    open_ports = []
    ports = range(start_port, end_port + 1)
    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        future_to_port = {
            executor.submit(is_port_open, port): port for port in ports
        }
        for future in as_completed(future_to_port):
            port = future_to_port[future]
            try:
                if future.result():
                    open_ports.append(port)
            except Exception:
                pass
    return sorted(open_ports)


def main():
    """Run the localhost port scanner demo."""
    print("Localhost Port Scanner")

    # Well-known ports that are commonly used or reserved
    start_port = 1
    end_port = 1024

    print(f"\nScanning localhost ({HOST}) ports {start_port}-{end_port}...")
    open_ports = scan_ports(start_port, end_port, max_workers=100)

    print(f"\nScan complete. {len(open_ports)} open port(s) found:")
    if open_ports:
        for port in open_ports:
            print(f"  Port {port}: open")
    else:
        print("  None found (expected on a typical machine with no local servers)")


if __name__ == "__main__":
    main()
```

## 5. Line-by-line explanation

- `import socket` — low-level TCP networking.
- `from concurrent.futures import ThreadPoolExecutor, as_completed` — thread
  pool for concurrent scanning and completion-order iteration.
- `HOST = "127.0.0.1"` — localhost only; never scans external hosts.
- `TIMEOUT = 0.5` — half-second timeout per port so the scan doesn't hang on
  filtered ports.
- `is_port_open(port)` — `connect_ex` returns 0 on success (port open), an
  error code otherwise (closed/filtered). Returns a bool.
- `scan_ports(...)` — submits one task per port; `as_completed` yields futures
  as they finish; collects ports where `future.result()` is True; returns
  `sorted()`.
- `main()` — scans ports 1–1024 with 100 workers, prints open ports or a
  "None found" message.
- `if __name__ == "__main__": main()` — entry guard.

## 6. How to run it, with sample input and real output

Run the program from the repository root:

```
python 09-databases-and-networking/90-localhost-port-scanner/main.py
```

Sample run (open ports vary by machine):

```
Localhost Port Scanner

Scanning localhost (127.0.0.1) ports 1-1024...

Scan complete. 2 open port(s) found:
  Port 135: open
  Port 445: open
```

Real output captured from the terminal:

- On a typical Windows machine, ports 135 (RPC) and 445 (SMB) may be open.
- On a machine with no local servers → `None found`.
- The scan completes quickly (~a few seconds) thanks to 100 concurrent
  workers and 0.5s timeouts.

## 7. Key concepts learned

- `socket.connect_ex((host, port))`: returns 0 on success, an error code
  otherwise — simpler than `connect` + try/except for port scanning.
- `settimeout(0.5)`: prevents hanging on filtered/unresponsive ports.
- `ThreadPoolExecutor`: scans many ports concurrently (I/O-bound work where
  threads help because most time is spent waiting for network responses).
- `as_completed`: processes results as soon as each future finishes, not in
  submission order.
- `sorted(open_ports)`: deterministic output order.

## 8. Complexity

- Time: O(ports / max_workers × TIMEOUT) roughly — concurrent scanning is
  much faster than sequential.
- Space: O(open_ports) for the results list plus O(max_workers) threads.

## 9. Try it Yourself

Add a `--host` argument to scan a different host (only scan hosts you own or
have permission to test). Also add a `--ports` argument to scan a custom
list instead of a range. Test both responsibly.