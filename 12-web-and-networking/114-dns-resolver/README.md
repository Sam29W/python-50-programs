# Program 114: DNS Resolver from Scratch

## Problem
Implement a DNS resolver from scratch with support for recursive resolution, caching, and various record types.

## Approach
**DNS Resolver**: Implements DNS protocol (RFC 1035) with:
- Recursive resolution from root servers
- DNS packet encoding/decoding
- Support for A, AAAA, CNAME, MX, TXT, SRV records
- Caching with TTL
- Zone file management
- Reverse DNS (PTR records)
- DNSSEC concepts
- DNS over HTTPS (DoH)
- EDNS(0) extensions

## How to Run
```bash
python 12-web-and-networking/114-dns-resolver/main.py
```

## Sample Output
```
=== DNS RESOLVER FROM SCRATCH ===

--- Basic DNS Resolution ---
google.com: ['142.250.190.46', '142.250.190.47']
github.com: ['140.82.121.3']
python.org: ['151.101.193.168', '151.101.129.168']
```

## Try It Yourself
1. Implement DNSSEC validation
2. Add DNS over TLS (DoT) support
3. Implement DNS load balancing
4. Add DNS zone transfer (AXFR/IXFR)