import socket
import sys
import time
from concurrent.futures import ThreadPoolExecutor

def scan_port(target_ip, port):
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.settimeout(0.5)
            result_code = sock.connect_ex((target_ip,port))
            if result_code == 0:
                return port
    except socket.gaierror:
        pass
    except Exception as e:
        print(f"[ERROR] Could not scan port{port} : {e}")
    return None

if __name__ == "__main__":
    print("---Scan Started---")
    try:
        target_host = input("Please enter IP address or domain to scan: ")#You can try with your computer by writing 127.0.0.1
        try:
            target_ip = socket.gethostbyname(target_host)
            print(f"Target resolved: {target_host} --> {target_ip}")
        except socket.gaierror:
            print(f"[ERROR] Could not resolve hostname: {target_host}. Exiting.")
            sys.exit(1) 
        print("\nEnter ports to scan(22,80,443...)")
        port_input = input("or enter 'all' to scan all ports :").strip()
        if port_input.lower() == 'all':
            ports_to_scan = range(1,65535)
        else:
            ports_to_scan = [int(p) for p in port_input.split(',')]
            print(f"[+] Preparing to scan specific ports: {ports_to_scan}")
        
        MAX_WORKERS = 100
        open_ports_list = []
        start_time = time.time()

        # 'with' block automatically manages and cleans up the threads
        with ThreadPoolExecutor(max_workers=MAX_WORKERS) as executor:
            # 'executor.map()' is the "M" button.
                # It takes our job list ('ports_to_scan') and maps
                # each job to our worker function ('scan_port').
                # It runs 100 jobs at a time in parallel!
                #
                # We must use 'lambda' to pass the 'target_ip'
                # as a fixed argument to the function.
                results = executor.map(lambda port: scan_port(target_ip, port), ports_to_scan)
            
                # 4. Collect results
                for port_result in results:
                    if port_result is not None:
                        # If the function returned a port (not 'None'),
                        # it means the port is open.
                        print(f"  [!!!] OPEN PORT FOUND: {port_result}")
                        open_ports_list.append(port_result)

            # 5. Report
                end_time = time.time()
                duration = end_time - start_time
            
                print("\n--- Scan Finished ---")
                print(f"  Target: {target_ip}")
                print(f"  Open Ports Found: {sorted(open_ports_list)}")
                print(f"  Scan completed in {duration:.2f} seconds.")
    except KeyboardInterrupt:
        print("\n[!] User interrupted the scan. Exiting.")
    except ValueError:
        print("\n[ERROR] Invalid port. Please enter numbers separated by commas (e.g., 80,443).")
    except Exception as e:
        print(f"\n[ERROR] An unexpected error occurred: {e}")
            
   