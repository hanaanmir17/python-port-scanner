import socket
import threading

# Take input
target = input("Enter target IP: ")
original_target = target

# Validate & resolve hostname
try:
    target = socket.gethostbyname(target)
except socket.gaierror:
    print("Invalid hostname or IP address")
    exit()

print("\n" + "="*50)
print(f"Scanning Target: {original_target} ({target})")
print("="*50)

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

# Function to scan ports
def scan_port(port, service):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(1)

    result = s.connect_ex((target, port))

    if result == 0:
        print(f"[OPEN ] Port {port:<5} | Service: {service}")
    else:
        print(f"[CLOSED] Port {port:<5} | Service: {service}")

    s.close()

# Multi-threading for faster scanning
threads = []

for port, service in ports.items():
    t = threading.Thread(target=scan_port, args=(port, service))
    threads.append(t)
    t.start()

for t in threads:
    t.join()

print("="*50)
input("\nScan complete. Press Enter to exit...")