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