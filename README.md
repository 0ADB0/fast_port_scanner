# Project 12: Fast Port Scanner (Multithreaded)

## Description

This tool is a high-speed, multithreaded port scanner. It serves as a powerful upgrade to a basic, sequential (single-threaded) scanner.

A basic scanner checks 65,535 ports one-by-one, which can take over 18 hours (at a 1-second timeout per port). This tool solves that problem by using a "thread pool" to check many ports simultaneously.

This project demonstrates a critical concept for any high-performance networking tool: **parallelism**. It uses Python's built-in `concurrent.futures.ThreadPoolExecutor`, which is the modern and highly efficient way to manage threads.

## Features

* **High-Speed Parallel Scanning:** Uses a `ThreadPoolExecutor` to run scans on dozens or hundreds of ports at the same time.
* **Modern Thread Management:** Leverages the `concurrent.futures` module, which is cleaner and safer than managing manual `threading.Thread` objects.
* **Flexible Targets:** Scans a user-defined target (IP or domain) and user-defined ports (specific list or all 65,535).
* **Safe by Default:** Defaults to scanning `127.0.0.1` (localhost) for safe testing.
* **Clean Results:** Collects all open ports and presents a clean, sorted list at the end, along with the total time taken.

## How to Use

1.  **Prerequisites:** This tool uses only built-in Python libraries (`socket`, `concurrent.futures`). No installation is required.
2.  **Run the Script:**
    ```bash
    python fast_scanner.py
    ```
3.  **Enter a Target:** You can press `Enter` to accept the default (`127.0.0.1`), or type any IP or domain (e.g., `scanme.nmap.org`).
4.  **Enter Ports:** You can type a comma-separated list (e.g., `80,443,8080`) or type `all` to scan every port from 1 to 65,535.

## Example Usage and Output

*(Scanning `127.0.0.1` for specific ports)*
--- Fast Port Scanner (ThreadPoolExecutor) Started --- Enter the target IP or domain (default: 127.0.0.1): [+] Target resolved: 127.0.0.1 -> 127.0.0.1

Enter ports to scan (e.g., '22,80,443') Or enter 'all' to scan all 65,535 ports (FAST!): 80,443,135 [+] Preparing to scan specific ports: [80, 443, 135] [+] Starting scan with 100 workers... [!!!] OPEN PORT FOUND: 135

--- Scan Finished --- Target: 127.0.0.1 Open Ports Found: [135] Scan completed in 0.52 seconds.


*(Scanning `127.0.0.1` for *all* ports - this is the 18-hour scan completed in minutes)*
--- Fast Port Scanner (ThreadPoolExecutor) Started --- Enter the target IP or domain (default: 127.0.0.1): [+] Target resolved: 127.0.0.1 -> 127.0.0.1

Enter ports to scan (e.g., '22,80,443') Or enter 'all' to scan all 65,535 ports (FAST!): all [+] Preparing to scan ALL ports (1-65535)... [+] Starting scan with 100 workers... [!!!] OPEN PORT FOUND: 135 [!!!] OPEN PORT FOUND: 445 ... (finds many more) ...

--- Scan Finished --- Target: 127.0.0.1 Open Ports Found: [135, 445, 5040, 7680, ...] Scan completed in 124.58 seconds.


## Disclaimer

⚠️ **FOR EDUCATIONAL AND AUTHORIZED USE ONLY.** ⚠️

This tool is designed to demonstrate high-performance networking concepts. It should **only** be used to test your own systems (like `127.0.0.1`) or on targets for which you have explicit, written permission (like `scanme.nmap.org`).

Unauthorized port scanning against third-party systems can be considered a hostile act and may be illegal.