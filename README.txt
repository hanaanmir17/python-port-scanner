Python Port Scanner

Description
This project is a multi-threaded port scanner built using Python. It takes a target IP address or hostname as input and scans a set of commonly used ports to determine whether they are open, closed or filtered (no answer).

The script uses socket programming to attempt connections and threading to improve scanning speed.

Features
- Accepts both IP addresses and hostnames
- Resolves hostnames to IP addresses
- Scans multiple ports concurrently using threading
- Identifies open, closed and filtered ports
- Displays associated common services (HTTP, SSH, FTP, etc.)

Technologies Used
- Python
- Socket module
- Threading module

How to Run:

1. Make sure Python is installed on your system

2. Open command prompt and navigate to the project folder: cd path_to_project

3. Run the script: python scanner.py

4. Enter a target when prompted: 
Example: 127.0.0.1 
Example: google.com


Example Output:

Scanning Target: localhost (127.0.0.1)

[OPEN    ] Port 445 | Service: SMB
[CLOSED  ] Port 80 | Service: HTTP
[CLOSED  ] Port 22 | Service: SSH


Notes:
This is a basic implementation intended for learning purposes. It demonstrates core networking concepts such as port scanning, socket connections, and concurrency.

Disclaimer:
This tool should only be used on systems you own or have permission to test.

Author:
Hanaan Mir