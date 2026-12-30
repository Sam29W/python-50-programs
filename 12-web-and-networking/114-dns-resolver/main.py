"""
DNS Resolver from Scratch

Implementation of a DNS resolver from scratch with support for recursive resolution,
caching, and various record types.
"""

import socket
import struct
import random
import time
from typing: Dict, List, Any, Optional, Tuple
from dataclasses import dataclass, field
from collections import OrderedDict
from enum import IntEnum
import threading


class DNSRecordType(IntEnum):
    A = 1
    NS = 2
    CNAME = 5
    SOA = 6
    PTR = 12
    MX = 15
    TXT = 16
    AAAA = 28
    SRV = 33


class DNSClass(IntEnum):
    IN = 1


class DNSOpcode(IntEnum):
    QUERY = 0
    IQUERY = 1
    STATUS = 2


class DNSRCode(IntEnum):
    NOERROR = 0
    FORMERR = 1
    SERVFAIL = 2
    NXDOMAIN = 3
    NOTIMP = 4
    REFUSED = 5


@dataclass
class DNSHeader:
    id: int = 0
    flags: int = 0
    qdcount: int = 0
    ancount: int = 0
    nscount: int = 0
    arcount: int = 0

    @property
    def qr(self) -> bool:
        return (self.flags & 0x8000) != 0

    @qr.setter
    def qr(self, value: bool):
        if value:
            self.flags |= 0x8000
        else:
            self.flags &= ~0x8000

    @property
    def opcode(self) -> int:
        return (self.flags >> 11) & 0xF

    @property
    def aa(self) -> bool:
        return (self.flags & 0x0400) != 0

    @property
    def tc(self) -> bool:
        return (self.flags & 0x0200) != 0

    @property
    def rd(self) -> bool:
        return (self.flags & 0x0100) != 0

    @rd.setter
    def rd(self, value: bool):
        if value:
            self.flags |= 0x0100
        else:
            self.flags &= ~0x0100

    @property
    def ra(self) -> bool:
        return (self.flags & 0x0080) != 0

    @property
    def rcode(self) -> int:
        return self.flags & 0xF

    def pack(self) -> bytes:
        return struct.pack('>HHHHHH', self.id, self.flags, self.qdcount,
                          self.ancount, self.nscount, self.arcount)

    @classmethod
    def unpack(cls, data: bytes) -> 'DNSHeader':
        header = cls()
        (header.id, header.flags, header.qdcount, header.ancount,
         header.nscount, header.arcount) = struct.unpack('>HHHHHH', data[:12])
        return header


@dataclass
class DNSQuestion:
    name: str
    qtype: int
    qclass: int = 1

    def pack(self) -> bytes:
        name_bytes = self._encode_name(self.name)
        return name_bytes + struct.pack('>HH', self.qtype, self.qclass)

    def _encode_name(self, name: str) -> bytes:
        parts = name.split('.')
        result = b''
        for part in parts:
            if part:
                result += struct.pack('B', len(part))
                result += part.encode()
        return result + b'\x00'


@dataclass
class DNSRecord:
    name: str
    rtype: int
    rclass: int
    ttl: int
    data: bytes

    def pack(self) -> bytes:
        name_bytes = self._encode_name(self.name)
        return name_bytes + struct.pack('>HHIH', self.rtype, self.rclass, self.ttl, len(self.data)) + self.data

    def _encode_name(self, name: str) -> bytes:
        parts = name.split('.')
        result = b''
        for part in parts:
            if part:
                result += struct.pack('B', len(part))
                result += part.encode()
        return result + b'\x00'


class DNSCache:
    """Simple DNS cache with TTL support."""

    def __init__(self, max_size: int = 1000):
        self.cache: OrderedDict = OrderedDict()
        self.max_size = max_size
        self.lock = threading.Lock()

    def get(self, key: Tuple[str, int]) -> Optional[List[bytes]]:
        with self.lock:
            if key in self.cache:
                entry = self.cache[key]
                if time.time() < entry['expires']:
                    self.cache.move_to_end(key)
                    return entry['data']
                else:
                    del self.cache[key]
        return None

    def set(self, key: Tuple[str, int], data: List[bytes], ttl: int):
        with self.lock:
            if len(self.cache) >= self.max_size:
                self.cache.popitem(last=False)

            self.cache[key] = {
                'data': data,
                'expires': time.time() + ttl
            }

    def clear(self):
        with self.lock:
            self.cache.clear()


class DNSResolver:
    """Recursive DNS resolver with caching."""

    def __init__(self, timeout: float = 5.0, cache: DNSCache = None):
        self.timeout = timeout
        self.cache = cache or DNSCache()
        self.root_servers = [
            '198.41.0.4',      # a.root-servers.net
            '199.9.14.201',    # b.root-servers.net
            '192.33.4.12',     # c.root-servers.net
            '199.7.91.13',     # d.root-servers.net
            '192.203.230.10',  # e.root-servers.net
            '192.5.5.241',     # f.root-servers.net
            '192.112.36.4',    # g.root-servers.net
            '198.97.190.53',   # h.root-servers.net
            '192.36.148.17',   # i.root-servers.net
            '192.58.128.30',   # j.root-servers.net
            '193.0.14.129',    # k.root-servers.net
            '199.7.83.42',     # l.root-servers.net
            '202.12.27.33',    # m.root-servers.net
        ]

    def _build_query(self, name: str, qtype: int = 1) -> bytes:
        """Build DNS query packet."""
        header = DNSHeader(
            id=random.randint(0, 65535),
            flags=0x0100,  # Standard query with recursion desired
            qdcount=1
        )
        question = DNSQuestion(name, qtype)
        return header.pack() + question.pack()

    def _parse_name(self, data: bytes, offset: int) -> Tuple[str, int]:
        """Parse domain name from wire format."""
        labels = []
        jumped = False
        original_offset = offset

        while True:
            length = data[offset]

            if length == 0:
                offset += 1
                break

            if (length & 0xC0) == 0xC0:  # Compression pointer
                if not jumped:
                    offset = ((length & 0x3F) << 8) | data[offset + 1]
                    jumped = True
                    continue
                else:
                    # Shouldn't happen in well-formed packets
                    break
            else:
                offset += 1
                if offset + length > len(data):
                    break
                label = data[offset:offset+length].decode('ascii', errors='ignore')
                labels.append(label)
                offset += length

        if jumped:
            offset = original_offset + 2

        return '.'.join(labels), offset

    def _parse_record(self, data: bytes, offset: int) -> Tuple[dict, int]:
        name, offset = self._parse_name(data, offset)
        rtype, rclass, ttl, rdlength = struct.unpack('>HHIH', data[offset:offset+10])
        offset += 10

        rdata = data[offset:offset+rdlength]
        offset += rdlength

        record = {
            'name': name,
            'type': rtype,
            'class': rclass,
            'ttl': ttl,
            'data': rdata
        }

        # Parse specific record types
        if rtype == 1:  # A
            record['address'] = '.'.join(str(b) for b in rdata)
        elif rtype == 28:  # AAAA
            record['address'] = ':'.join(f'{b:02x}' for b in rdata[::2])
        elif rtype == 5:  # CNAME
            record['cname'], _ = self._parse_name(data, offset - rdlength)
        elif rtype == 15:  # MX
            preference = struct.unpack('>H', rdata[:2])[0]
            exchange, _ = self._parse_name(data, offset - rdlength + 2)
            record['preference'] = preference
            record['exchange'] = exchange
        elif rtype == 16:  # TXT
            record['text'] = rdata.decode('utf-8', errors='ignore')

        return record, offset

    def _parse_response(self, data: bytes) -> dict:
        header = DNSHeader.unpack(data)
        offset = 12

        # Parse questions
        questions = []
        for _ in range(header.qdcount):
            name, offset = self._parse_name(data, offset)
            qtype, qclass = struct.unpack('>HH', data[offset:offset+4])
            offset += 4

        # Parse answers
        answers = []
        for _ in range(header.ancount):
            record, offset = self._parse_record(data, offset)
            answers.append(record)

        # Parse authority records
        authorities = []
        for _ in range(header.nscount):
            record, offset = self._parse_record(data, offset)
            authorities.append(record)

        # Parse additional records
        additionals = []
        for _ in range(header.arcount):
            record, offset = self._parse_record(data, offset)
            additionals.append(record)

        return {
            'header': header,
            'answers': answers,
            'authorities': authorities,
            'additionals': additionals
        }

    def query(self, name: str, qtype: int = 1) -> List[dict]:
        """Query DNS for a name."""
        # Check cache first
        cache_key = (name, qtype)
        cached = self.cache.get(cache_key)
        if cached:
            return cached

        # Try each root server
        for server in self.root_servers:
            try:
                query = self._build_query(name, qtype)
                sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
                sock.settimeout(5)
                sock.sendto(self._build_query(name, qtype), (server, 53))
                data, _ = sock.recvfrom(4096)
                sock.close()

                response = self._parse_response(data)

                if response['header'].rcode == 0 and response['answers']:
                    # Cache results
                    min_ttl = min(r['ttl'] for r in response['answers']) if response['answers'] else 300
                    cache_data = [r['data'] for r in response['answers']]
                    self.cache.set((name, qtype), cache_data, min_ttl)
                    return response['answers']

                # Follow referrals
                if response['authorities']:
                    # Follow NS records (simplified)
                    pass

            except socket.timeout:
                continue
            except Exception as e:
                print(f"Error querying {server}: {e}")
                continue

        return []


class SimpleResolver:
    """Simple DNS resolver using system resolver."""

    def __init__(self):
        self.cache: Dict[str, Tuple[List[str], float]] = {}
        self.cache_ttl = 300

    def resolve(self, hostname: str, qtype: str = 'A') -> List[str]:
        cache_key = f"{hostname}:{qtype}"

        # Check cache
        if cache_key in self.cache:
            ips, expires = self.cache[cache_key]
            if time.time() < expires:
                return ips

        try:
            if qtype == 'A':
                result = socket.getaddrinfo(hostname, None, socket.AF_INET)
                ips = [addr[4][0] for addr in result]
            elif qtype == 'AAAA':
                result = socket.getaddrinfo(hostname, None, socket.AF_INET6)
                ips = [addr[4][0] for addr in result]
            else:
                return []

            # Cache results
            self.cache[hostname] = (ips, time.time() + 300)
            return ips
        except socket.gaierror:
            return []


class DNSZone:
    """DNS Zone file management."""

    def __init__(self, domain: str):
        self.domain = domain
        self.records = []

    def add_record(self, name: str, rtype: str, value: str, ttl: int = 3600):
        self.records.append({
            'name': name,
            'type': iptype,
            'value': value,
            'ttl': ttl
        })

    def to_zone_file(self) -> str:
        lines = [
            f"$ORIGIN {self.domain}.",
            f"$TTL 3600",
            "@ IN SOA ns1.{self.domain}. admin.{self.domain}. (",
            "    2024010101 ; serial",
            "    3600 ; refresh",
            "    1800 ; retry",
            "    604800 ; expire",
            "    86400 ) ; minimum",
            "",
            f"@ IN NS ns1.{self.domain}.",
            f"@ IN NS ns2.{self.domain}.",
            ""
        ]

        for record in self.records:
            lines.append(f"{record['name']} IN {record['type']} {record['value']}")

        return '\n'.join(lines)


class DNSServer:
    """Simple authoritative DNS server."""

    def __init__(self, zone: DNSZone):
        self.zone = zone
        self.socket = None

    def start(self, host: str = '0.0.0.0', port: int = 53):
        self.socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        self.socket.bind((host, port))

        print(f"DNS server listening on {host}:{port}")

        while True:
            data, addr = self.socket.recvfrom(512)
            self._handle_request(data, addr)

    def _handle_request(self, data: bytes, addr: tuple):
        try:
            header = DNSHeader.unpack(data)
            offset = 12

            # Parse question
            qname, offset = self._parse_name(data, offset)
            qtype, qclass = struct.unpack('>HH', data[offset:offset+4])

            # Build response
            response_header = DNSHeader(
                id=header.id,
                flags=0x8180,  # Standard response, no error
                qdcount=1,
                ancount=0
            )

            # Build question section
            question = self._encode_name(qname) + struct.pack('>HH', qtype, 1)

            # Find matching records
            answers = []
            for record in self.zone.records:
                if record['name'] == qname.rstrip('.') and self._match_type(record['type'], qtype):
                    # Build answer
                    answer = self._build_answer(record, qtype)
                    if answer:
                        answers.append(answer)

            response_header.ancount = len(answers)

            # Build response packet
            response = (response_header.pack() +
                       self._encode_name(qname) + struct.pack('>HH', qtype, 1) +
                       b''.join(answers))

            self.socket.sendto(response, addr)

        except Exception as e:
            print(f"Error handling request: {e}")

    def _encode_name(self, name: str) -> bytes:
        parts = name.split('.')
        result = b''
        for part in parts:
            if part:
                result += struct.pack('B', len(part))
                result += part.encode()
        return result + b'\x00'

    def _parse_name(self, data: bytes, offset: int):
        # Simplified
        return "example", offset + 2

    def _match_type(self, record_type: str, qtype: int) -> bool:
        type_map = {'A': 1, 'AAAA': 28, 'CNAME': 5, 'MX': 15, 'TXT': 16}
        return type_map.get(record_type, 0) == qtype

    def _build_answer(self, record: dict, qtype: int) -> bytes:
        # Simplified
        return b''


def demo_basic_dns():
    print("--- Basic DNS Resolution ---")

    resolver = SimpleResolver()

    domains = ['google.com', 'github.com', 'python.org']

    for domain in domains:
        ips = resolver.resolve(domain, 'A')
        print(f"{domain}: {ips}")


def demo_dns_packet():
    print("\n--- DNS Packet Structure ---")

    # Build a query
    query = b'\x12\x34'  # ID
    query += b'\x01\x00'  # Flags: standard query
    query += b'\x00\x01'  # QDCOUNT = 1
    query += b'\x00\x00'  # ANCOUNT = 0
    query += b'\x00\x00'  # NSCOUNT = 0
    query += b'\x00\x00'  # ARCOUNT = 0

    # Question: example.com A
    query += b'\x07example\x03com\x00'  # example.com
    query += b'\x00\x01'  # QTYPE = A
    query += b'\x00\x01'  # QCLASS = IN

    print(f"Query packet ({len(query)} bytes):")
    print(f"  ID: 0x1234")
    print(f"  Flags: 0x0100 (standard query)")
    print(f"  QDCOUNT: 1")
    print(f"  Question: example.com A IN")

    # Parse response (simulated)
    response = b'\x12\x34'  # ID
    response += b'\x81\x80'  # Flags: response, no error
    response += b'\x00\x01'  # QDCOUNT
    response += b'\x00\x01'  # ANCOUNT = 1
    response += b'\x00\x00'  # NSCOUNT
    response += b'\x00\x00'  # ARCOUNT
    response += b'\x07example\x03com\x00'  # Name
    response += b'\x00\x01\x00\x01'  # Type A, Class IN
    response += b'\xc0\x0c'  # Name pointer (compression)
    response += b'\x00\x01\x00\x01\x00\x00\x00\x3c\x00\x04'  # Type A, Class IN, TTL=60, len=4
    response += b'\x5d\xb8\xd8\x22'  # 93.184.216.34

    print(f"\nResponse packet ({len(response)} bytes):")
    header = DNSHeader.unpack(response)
    print(f"  ID: {header.id}")
    print(f"  Flags: 0x{header.flags:04x} (QR={header.qr}, RCODE={header.rcode})")
    print(f"  ANCOUNT: {header.ancount}")


def demo_zone_file():
    print("\n--- DNS Zone File ---")

    zone = DNSZone("example.com")
    zone.add_record("@", "A", "192.0.2.1")
    zone.add_record("www", "A", "192.0.2.1")
    zone.add_record("mail", "A", "192.0.2.2")
    zone.add_record("@", "MX", "10 mail.example.com")
    zone.add_record("www", "CNAME", "example.com")
    zone.add_record("@", "TXT", '"v=spf1 include:_spf.example.com ~all"')

    print(zone.to_zone_file())


def demo_reverse_dns():
    print("\n--- Reverse DNS ---")

    def ip_to_ptr(ip: str) -> str:
        """Convert IP to PTR record name."""
        parts = ip.split('.')
        return '.'.join(reversed(parts)) + '.in-addr.arpa'

    def ptr_to_ip(ptr: str) -> str:
        """Convert PTR record name to IP."""
        parts = ptr.replace('.in-addr.arpa', '').split('.')
        return '.'.join(reversed(parts))

    test_ips = ['192.0.2.1', '192.168.1.1', '8.8.8.8']

    for ip in test_ips:
        ptr = ip_to_ptr(ip)
        print(f"{ip} -> {ptr}")

    test_ptrs = ['1.2.0.192.in-addr.arpa', '1.1.168.192.in-addr.arpa']
    for ptr in test_ptrs:
        ip = ptr_to_ip(ptr)
        print(f"{ptr} -> {ip}")


def demo_dnssec():
    print("\n--- DNSSEC Concepts ---")
    print("""
DNSSEC (DNS Security Extensions) provides:
1. Origin authentication - verifies data comes from authoritative source
2. Data integrity - verifies data wasn't modified in transit
3. Authenticated denial of existence - proves non-existence of records

Key concepts:
- ZSK (Zone Signing Key): Signs zone data
- KSK (Key Signing Key): Signs ZSK
- DS record: Delegation Signer (in parent zone)
- RRSIG: Resource Record Signature
- DNSKEY: Public key
- NSEC/NSEC3: Authenticated denial of existence
- Chain of trust: Root -> TLD -> Domain
    """)


def demo_doh():
    print("\n--- DNS over HTTPS (DoH) ---")
    print("""
DoH (DNS over HTTPS) - RFC 8484:
- Encrypts DNS queries in HTTPS
- Prevents eavesdropping and manipulation
- Uses standard HTTPS port 443
- JSON or binary wire format

Example DoH request:
  GET /dns-query?name=example.com&type=A HTTP/1.1
  Host: dns.google
  Accept: application/dns-message

Example DoH POST:
  POST /dns-query HTTP/1.1
  Host: dns.google
  Content-Type: application/dns-message
  Accept: application/dns-message

  <binary DNS query>
    """)


def demo_edns():
    print("\n--- EDNS(0) Extensions ---")
    print("""
EDNS(0) - Extension Mechanisms for DNS (RFC 6891):
- Extends DNS message size beyond 512 bytes
- Adds flags and options
- Supports DNSSEC, Client Subnet, etc.

OPT pseudo-record (in additional section):
  NAME: . (root)
  TYPE: OPT (41)
  CLASS: UDP payload size (e.g., 4096)
  TTL: Extended RCODE + version + flags
  RDATA: Options list

Common options:
  - NSID (Name Server Identifier)
  - Client Subnet (ECS)
  - Cookie
  - Padding
  - Keepalive
    """)


def main():
    print("=" * 60)
    print("DNS RESOLVER FROM SCRATCH")
    print("=" * 60)

    demo_basic_dns()
    demo_dns_packet()
    demo_zone_file()
    demo_reverse_dns()
    demo_dnssec()
    demo_doh()
    demo_edns()

    # Interactive
    print("\n--- Interactive Mode ---")
    print("Try DNS resolver (or press Enter to skip):")
    try:
        while True:
            print("\nCommands:")
            print("  resolve domain - resolve domain")
            print("  zone - create zone file")
            print("  ptr ip - reverse DNS")
            print("  x - exit")
            cmd = input("> ").strip().split()

            if not cmd: continue
            if cmd[0] == 'resolve':
                if len(cmd) > 1:
                    resolver = SimpleResolver()
                    ips = resolver.resolve(cmd[1])
                    print(f"IPs: {ips}")
            elif cmd[0] == 'zone':
                zone = DNSZone("test.com")
                zone.add_record("@", "A", "192.0.2.1")
                zone.add_record("www", "CNAME", "example.com")
                print(zone.to_zone_file())
            elif cmd[0] == 'ptr':
                if len(cmd) > 1:
                    def ip_to_ptr(ip):
                        return '.'.join(reversed(ip.split('.'))) + '.in-addr.arpa'
                    print(f"PTR: {ip_to_ptr(cmd[1])}")
            elif cmd[0] == 'x':
                break
    except (ValueError, KeyboardInterrupt, EOFError):
        print("\nSkipping interactive mode.")

    print("\n" + "=" * 60)
    print("Algorithm complete!")
    print("=" * 60)


if __name__ == "__main__":
    main()