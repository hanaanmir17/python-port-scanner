import errno
import socket
import threading

# Common ports
ports = {
    21: "FTP",
    22: "SSH",
    23: "Telnet",
    25: "SMTP",
    53: "DNS",
    80: "HTTP",
    110: "POP3",
    139: "NetBIOS",
    143: "IMAP",
    443: "HTTPS",
    445: "SMB",
    3389: "RDP"
}

# Windows takes about 2 seconds to report a refused connection
TIMEOUT_SECONDS = 3


# Function to check one port
def scan_port(target, port):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.settimeout(TIMEOUT_SECONDS)
        result = s.connect_ex((target, port))

    if result == 0:
        return "OPEN"
    if result == errno.ECONNREFUSED:
        return "CLOSED"
    # No answer: a firewall may be dropping the traffic, or the host is down
    return "FILTERED"


def print_port(target, port, service):
    print(f"[{scan_port(target, port):<8}] Port {port:<5} | Service: {service}")


def main():
    # Take input
    original_target = input("Enter target IP: ")

    # Validate & resolve hostname
    try:
        target = socket.gethostbyname(original_target)
    except socket.gaierror:
        print("Invalid hostname or IP address")
        return

    print("\n" + "="*50)
    print(f"Scanning Target: {original_target} ({target})")
    print("="*50)

    # Multi-threading for faster scanning
    threads = []

    for port, service in ports.items():
        t = threading.Thread(target=print_port, args=(target, port, service))
        threads.append(t)
        t.start()

    for t in threads:
        t.join()

    print("="*50)
    input("\nScan complete. Press Enter to exit...")


if __name__ == "__main__":
    main()
