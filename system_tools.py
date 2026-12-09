import socket

def network_interfaces():
    print("\nLocal hostname:", socket.gethostname())
    try:
        print("Local addresses:")
        seen = set()
        for item in socket.getaddrinfo(socket.gethostname(), None):
            address = item[4][0]
            if address not in seen:
                print(" -", address)
                seen.add(address)
    except socket.gaierror as exc:
        print("Could not enumerate addresses:", exc)
    print("\nNote: Python's standard library provides a limited interface view.")
