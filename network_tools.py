import socket
import ssl
from datetime import datetime, timezone

def _clean_domain(domain):
    domain = domain.strip().lower()
    if "://" in domain:
        domain = domain.split("://", 1)[1]
    return domain.split("/", 1)[0].split(":", 1)[0]

def domain_info(domain):
    host = _clean_domain(domain)
    print(f"\nDomain: {host}")
    try:
        print("IP addresses:")
        for item in sorted({x[4][0] for x in socket.getaddrinfo(host, None)}):
            print(f" - {item}")
    except socket.gaierror as exc:
        print(f"Lookup failed: {exc}")

def dns_lookup(domain):
    host = _clean_domain(domain)
    print(f"\nDNS / address lookup for {host}")
    try:
        results = socket.getaddrinfo(host, None)
        for family, _, _, _, sockaddr in results:
            kind = "IPv6" if family == socket.AF_INET6 else "IPv4"
            print(f"{kind}: {sockaddr[0]}")
    except socket.gaierror as exc:
        print(f"DNS lookup failed: {exc}")

def ssl_inspect(domain):
    host = _clean_domain(domain)
    context = ssl.create_default_context()
    with socket.create_connection((host, 443), timeout=8) as sock:
        with context.wrap_socket(sock, server_hostname=host) as secure:
            cert = secure.getpeercert()
    print(f"\nSSL certificate for {host}")
    print("Subject:", cert.get("subject"))
    print("Issuer:", cert.get("issuer"))
    print("Valid from:", cert.get("notBefore"))
    print("Valid until:", cert.get("notAfter"))
    print("TLS version:", secure.version())
