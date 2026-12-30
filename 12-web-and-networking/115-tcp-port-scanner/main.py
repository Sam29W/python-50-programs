"""
TCP Port Scanner from Scratch

Implementation of a TCP port scanner with various scan types,
service detection, and OS fingerprinting.
"""

import socket
import threading
import time
import struct
import random
from typing: Dict, List, Any, Optional, Tuple
from dataclasses import dataclass
from concurrent.futures import ThreadPoolExecutor, as_completed
from enum import Enum
import sys


class ScanType(Enum):
    CONNECT = "connect"      # Full TCP connect scan
    SYN = "syn"              # SYN scan (half-open)
    ACK = "ack"              # ACK scan
    FIN = "fin"              # FIN scan
    NULL = "null"            # NULL scan
    XMAS = "xmas"            # XMAS scan
    UDP = "udp"              # UDP scan


@dataclass
class ScanResult:
    port: int
    state: str  # open, closed, filtered, open|filtered
    service: str = ""
    version: str = ""
    reason: str = ""


class PortScanner:
    """Multi-threaded port scanner with various scan types."""

    def __init__(self, target: str, ports: List[int] = None,
                 timeout: float = 2.0, threads: int = 100):
        self.target = target
        self.ports = ports or list(range(1, 1025))
        self.timeout = timeout
        self.threads = threads
        self.results: List[ScanResult] = []
        self.lock = threading.Lock()
        self.scanned = 0
        self.start_time = 0

        # Common port to service mapping
        self.common_ports = {
            20: "ftp-data", 21: "ftp", 22: "ssh", 22: "ssh",
            23: "telnet", 25: "smtp", 53: "dns", 67: "dhcp",
            68: "dhcp", 69: "tftp", 80: "http", 110: "pop3",
            111: "rpcbind", 113: "ident", 119: "nntp",
            123: "ntp", 135: "msrpc", 137: "netbios-ns",
            138: "netbios-dgm", 139: "netbios-ssn",
            143: "imap", 161: "snmp", 162: "snmptrap",
            179: "bgp", 389: "ldap", 443: "https", 445: "microsoft-ds",
            465: "smtps", 514: "syslog", 515: "printer",
            587: "submission", 631: "ipp", 636: "ldaps",
            993: "imaps", 995: "pop3s", 1080: "socks",
            1433: "ms-sql-s", 1521: "oracle", 1723: "pptp",
            3306: "mysql", 3389: "rdp", 5432: "postgresql",
            5900: "vnc", 6379: "redis", 8080: "http-proxy",
            8443: "https-alt", 27017: "mongodb",
        }

    def get_service_name(self, port: int) -> str:
        return self.common_ports.get(port, "unknown")

    def scan_connect(self, port: int) -> ScanResult:
        """TCP Connect scan - full three-way handshake."""
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(2)
            result = sock.connect_ex((self.target, port))
            sock.close()

            if result == 0:
                return ScanResult(port, "open", self.get_service_name(port))
            else:
                return ScanResult(port, "closed", "", "", "connection refused")
        except socket.timeout:
            return ScanResult(port, "filtered", "", "", "timeout")
        except Exception as e:
            return ScanResult(port, "error", "", "", str(e))

    def scan_syn(self, port: int) -> ScanResult:
        """SYN scan - send SYN, wait for SYN-ACK (requires raw sockets/root)."""
        # Note: This requires raw sockets and root privileges on Linux
        # This is a simplified version using connect with short timeout
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(0.5)
            result = sock.connect_ex((self.target, port))
            sock.close()

            if result == 0:
                return ScanResult(port, "open", self.get_service_name(port))
            elif result == 111:  # Connection refused
                return ScanResult(port, "closed", "", "", "connection refused")
            else:
                return ScanResult(port, "filtered", "", "", "no response")
        except socket.timeout:
            return ScanResult(port, "filtered", "", "", "timeout")
        except Exception as e:
            return ScanResult(port, "error", "", "", str(e))

    def scan_udp(self, port: int) -> ScanResult:
        """UDP scan - send empty packet, wait for response."""
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            sock.settimeout(3)
            sock.sendto(b'', (self.target, port))

            try:
                data, _ = sock.recvfrom(1024)
                sock.close()
                return ScanResult(port, "open", self.get_service_name(port), "", "udp response")
            except socket.timeout:
                # Could be open|filtered
                return ScanResult(port, "open|filtered", self.get_service_name(port), "", "no response")
            except ConnectionRefusedError:
                return ScanResult(port, "closed", "", "", "connection refused")
        except Exception as e:
            return ScanResult(port, "error", "", "", str(e))

    def scan_port(self, port: int, scan_type: ScanType = ScanType.CONNECT) -> ScanResult:
        """Dispatch to appropriate scan method."""
        if scan_type == ScanType.CONNECT:
            return self.scan_connect(port)
        elif scan_type == ScanType.SYN:
            return self.scan_syn(port)
        elif scan_type == ScanType.UDP:
            return self.scan_udp(port)
        else:
            # For other scan types, fall back to connect
            return self.scan_connect(port)

    def scan(self, scan_type: ScanType = ScanType.CONNECT) -> List[ScanResult]:
        """Scan all ports."""
        self.results = []
        self.scanned = 0
        self.start_time = time.time()

        print(f"Scanning {self.target} - {len(self.ports)} ports ({scan_type.value} scan)")

        with ThreadPoolExecutor(max_workers=self.threads) as executor:
            futures = {executor.submit(self.scan_port, port, scan_type): port
                      for port in self.ports}

            for future in as_completed(futures):
                result = future.result()
                with self.lock:
                    self.results.append(result)
                    self.scanned += 1
                    if self.scanned % 100 == 0:
                        elapsed = time.time() - self.start_time
                        rate = self.scanned / elapsed if elapsed > 0 else 0
                        print(f"  Progress: {self.scanned}/{len(self.ports)} ({rate:.0f} ports/sec)")

        elapsed = time.time() - self.start_time
        open_ports = [r for r in self.results if r.state == "open"]
        print(f"\nScan complete in {elapsed:.2f}s")
        print(f"Open ports: {len(open_ports)}")
        for r in open_ports:
            print(f"  {r.port}/{self.get_service_name(r.port)} - {r.state}")

        return self.results


class ServiceDetector:
    """Service version detection."""

    # Common service probes
    PROBES = {
        21: b"HELP\r\n",  # FTP
        22: b"",  # SSH - banner grab
        25: b"EHLO test\r\n",  # SMTP
        80: b"GET / HTTP/1.0\r\n\r\n",  # HTTP
        110: b"USER test\r\n",  # POP3
        111: b"\x00\x00\x00\x00\x00\x00\x00\x02",  # RPC
        143: b"A001 CAPABILITY\r\n",  # IMAP
        443: b"GET / HTTP/1.1\r\nHost: test\r\n\r\n",  # HTTPS (would need SSL)
        445: b"\x00\x00\x00\x85",  # SMB
        3306: b"\x0a\x00\x00\x00\x0a",  # MySQL handshake
        5432: b"\x00\x00\x00\x08\x04\xd2\x16\x2f",  # PostgreSQL
        6379: b"INFO\r\n",  # Redis
        27017: b"\x3a\x00\x00\x00\x10\x00\x00\x00\x00\x00\x00\x00\x10\x00\x00\x00admin\x00\x00\x00\x00\x00\x00\x00\x00\xff\xff\xff\xff\x00",  # MongoDB
    }

    @classmethod
    def detect_service(cls, target: str, port: int, timeout: float = 3.0) -> str:
        """Attempt to identify service version."""
        probe = cls.PROBES.get(port, b"")

        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(timeout)
            sock.connect((target, port))

            if probe:
                sock.send(probe)

            # Try to read banner
            sock.settimeout(2)
            banner = b""
            try:
                banner = sock.recv(1024)
            except:
                pass
            sock.close()

            if banner:
                return banner.decode('utf-8', errors='ignore').strip()[:200]
        except:
            pass

        return ""


class OSFingerprint:
    """Basic OS fingerprinting using TCP/IP stack behavior."""

    @classmethod
    def fingerprint(cls, target: str) -> Dict[str, str]:
        """Basic OS fingerprinting."""
        results = {}

        # TTL analysis
        try:
            # Send ICMP echo (requires raw sockets/root)
            # Simplified: use ping-like approach
            sock = socket.socket(socket.AF_INET, socket.SOCK_RAW, socket.IPPROTO_ICMP)
            sock.settimeout(2)

            # Simple ICMP echo
            icmp_id = os.getpid() & 0xFFFF
            icmp_seq = 1
            checksum = 0
            header = struct.pack('!BBHHH', 8, 0, checksum, icmp_id, icmp_seq)
            data = b'ping'
            checksum = cls._checksum(header + data)
            header = struct.pack('!BBHHH', 8, 0, checksum, icmp_id, icmp_seq)
            packet = header + data

            sock.sendto(packet, (target, 1))
            sock.settimeout(2)
            reply, _ = sock.recvfrom(1024)

            # Extract TTL from IP header
            ip_header = reply[:20]
            ttl = struct.unpack('!B', ip_header[8:9])[0]

            results['ttl'] = str(ttl)
            if ttl <= 64:
                results['os_guess'] = 'Linux/Unix'
            elif ttl <= 128:
                results['os_guess'] = 'Windows'
            else:
                results['os_guess'] = 'Network device'

        except:
            results['os_guess'] = 'Unknown'

        return results

    @staticmethod
    def _checksum(data: bytes) -> int:
        """Calculate Internet checksum."""
        if len(data) % 2:
            data += b'\x00'
        s = sum(struct.unpack('!%dH' % (len(data) // 2), data))
        s = (s >> 16) + (s & 0xffff)
        s += s >> 16
        return ~s & 0xffff


def demo_connect_scan():
    print("--- TCP Connect Scan ---")

    scanner = PortScanner("localhost", ports=[22, 80, 443, 8080, 22, 21, 25, 53])
    results = scanner.scan(ScanType.CONNECT)

    print(f"Scanned {len(scanner.ports)} ports in {len(scanner.results)} results")
    for r in scanner.results:
        if r.state == "open":
            print(f"  Port {r.port}: {r.state} ({r.service})")


def demo_syn_scan():
    print("\n--- SYN Scan ---")

    scanner = PortScanner("localhost", ports=[22, 80, 443, 3306, 5432])
    results = scanner.scan(ScanType.SYN)

    for r in scanner.results:
        if r.state != "closed":
            print(f"  Port {r.port}: {r.state} ({r.service})")


def demo_udp_scan():
    print("\n--- UDP Scan ---")

    scanner = PortScanner("localhost", ports=[53, 67, 68, 69, 123, 161, 162])
    results = scanner.scan(ScanType.UDP)

    for r in scanner.results:
        if r.state in ["open", "open|filtered"]:
            print(f"  Port {r.port}: {r.state} ({r.service})")


def demo_service_detection():
    print("\n--- Service Detection ---")

    detector = ServiceDetector()

    # Test common ports
    test_targets = [
        ("localhost", 22),
        ("localhost", 80),
        ("localhost", 443),
    ]

    for target, port in test_targets:
        try:
            banner = ServiceDetector.detect_service(target, port)
            if banner:
                print(f"Port {port}: {banner[:100]}")
        except:
            pass


def demo_os_fingerprinting():
    print("\n--- OS Fingerprinting ---")
    print("Note: OS fingerprinting requires raw sockets (root privileges)")
    print("This is a conceptual demonstration:")

    print("""
TCP/IP Stack Fingerprinting Techniques:
1. TTL Analysis:
   - Linux/Unix: TTL ~64
   - Windows: TTL ~128
   - Network devices: TTL ~255

2. TCP Window Size:
   - Linux: 5840, 5720, 14600
   - Windows: 65535, 64240, 8192

3. TCP Options Order:
   - Linux: MSS, NOP, WScale, NOP, NOP, SACKOK
   - Windows: MSS, NOP, WScale, NOP, NOP, SACKOK

4. IP ID Sequence:
   - Incremental: Linux, BSD
   - Random: Windows, OpenBSD
   - Constant: Some printers/routers

5. TCP ISN Generation:
   - PRNG-based: Modern Linux, Windows
   - Time-based: Older systems
   - Constant: Some embedded devices
    """)


def demo_comprehensive_scan():
    print("\n--- Comprehensive Scan ---")

    target = "localhost"
    ports = [21, 22, 23, 25, 53, 80, 110, 111, 135, 139, 143, 443, 445, 993, 995, 1433, 3306, 3389, 5432, 5900, 8080]

    scanner = PortScanner("localhost", ports=ports, threads=50)
    results = scanner.scan(ScanType.CONNECT)

    open_ports = [r for r in scanner.results if r.state == "open"]
    print(f"\nOpen ports on {target}:")
    for r in open_ports:
        service = scanner.get_service_name(r.port)
        print(f"  {r.port}/tcp  open  {service}")


def demo_stealth_scans():
    print("\n--- Stealth Scan Techniques ---")
    print("""
Advanced Scan Types (conceptual):

1. FIN Scan:
   - Send FIN packet
   - Closed ports respond with RST
   - Open ports drop packet (RFC 793)

2. NULL Scan:
   - Send packet with no flags
   - Same behavior as FIN

3. XMAS Scan:
   - Send FIN + PSH + URG flags
   - Same behavior as FIN

3. ACK Scan:
   - Send ACK packet
   - Determine filtered vs unfiltered ports
   - No state created on target

4. Idle/Zombie Scan:
   - Use idle host to scan target
   - Spoof source IP
   - Measure IP ID increments

5. Fragmentation Scan:
   - Fragment probe packets
   - Evade simple packet filters

6. Decoy Scan:
   - Mix real scan with decoy scans
   - Hide real scanner IP
    """)


def demo_evasion():
    print("\n--- Evasion Techniques ---")
    print("""
Firewall/IDS Evasion Techniques:

1. Fragmentation:
   - Split probe across multiple packets
   - Use '-f' in nmap

2. Decoys:
   - '-D RND:10' for random decoys
   - '-D 192.168.1.1,192.168.1.2,ME'

3. Source Port Manipulation:
   - '-g 53' (use port 53)
   - Bypass stateless rules

3. Timing Templates:
   - '-T0' (paranoid) - 5 min between probes
   - '-T1' (sneaky) - 15 sec
   - '-T2' (polite) - 0.4 sec
   - '-T3' (normal) - default
   - '-T4' (aggressive) - 1.25 sec
   - '-T5' (insane) - 0.5 sec

4. Bad Checksums:
   - Send packets with invalid checksums
   - Some firewalls don't verify

5. MTU Manipulation:
   - Fragment at unusual boundaries
    """)


def demo_banner_grabbing():
    print("\n--- Banner Grabbing ---")

    def grab_banner(target: str, port: int, timeout: float = 3) -> str:
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(timeout)
            sock.connect((target, port))

            # Send protocol-specific probe
            probes = {
                21: b"HELP\r\n",  # FTP
                22: b"",  # SSH
                25: b"EHLO test\r\n",  # SMTP
                80: b"GET / HTTP/1.0\r\n\r\n",  # HTTP
                110: b"USER test\r\n",  # POP3
                111: b"\x00" * 8,  # RPC
                143: b"A001 CAPABILITY\r\n",  # IMAP
                443: b"",  # HTTPS (SSL needed)
                445: b"\x00" * 4,  # SMB
                3306: b"\x0a",  # MySQL
                5432: b"\x00\x00\x00\x08\x04\xd2\x16\x2f",  # PostgreSQL
                6379: b"INFO\r\n",  # Redis
            }

            probe = {port: b""}.get(port, b"")
            if probe:
                sock.send(probe)

            sock.settimeout(2)
            banner = sock.recv(1024)
            sock.close()
            return banner.decode('utf-8', errors='ignore').strip()
        except:
            return ""

    print("Banner grabbing implemented (requires open ports)")


def main():
    print("=" * 60)
    print("TCP PORT SCANNER FROM SCRATCH")
    print("=" * 60)

    demo_connect_scan()
    demo_syn_scan()
    demo_udp_scan()
    demo_service_detection()
    demo_os_fingerprinting()
    demo_comprehensive_scan()
    demo_stealth_scans()
    demo_evasion()
    demo_banner_grabbing()

    # Interactive
    print("\n--- Interactive Mode ---")
    print("Try port scanner (or press Enter to skip):")
    try:
        while True:
            print("\nCommands:")
            print("  scan target ports - scan target")
            print("  service target port - detect service")
            print("  x - exit")
            cmd = input("> ").strip().split()

            if not cmd: continue
            if cmd[0] == 'scan':
                target = cmd[1] if len(cmd) > 1 else "localhost"
                ports = list(map(int, cmd[2].split(','))) if len(cmd) > 2 else [22, 80, 443, 8080]
                scanner = PortScanner(target, ports=ports)
                scanner.scan(ScanType.CONNECT)
            elif cmd[0] == 'service':
                target = cmd[1] if len(cmd) > 1 else "localhost"
                port = int(cmd[2]) if len(cmd) > 2 else 80
                banner = ServiceDetector.detect_service(target, port)
                if banner:
                    print(f"Banner: {banner[:200]}")
            elif cmd[0] == 'x':
                break
    except (ValueError, KeyboardInterrupt, EOFError):
        print("\nSkipping interactive mode.")

    print("\n" + "=" * 60)
    print("Algorithm complete!")
    print("=" * 60)


if __name__ == "__main__":
    main()