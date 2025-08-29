
"""
"""

import socket
import threading


def scan_port(host, port):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(0.5)  
        result = sock.connect_ex((host, port))
        if result == 0:
            print(f"[✔] Port {port} is OPEN")
        sock.close()
    except Exception as e:
        pass  


def run_port_scanner(host, start_port, end_port):
    print(f"\n[+] Scanning host: {host}")
    print(f"[+] Ports: {start_port} - {end_port}\n")

    threads = []
    for port in range(start_port, end_port + 1):
        thread = threading.Thread(target=scan_port, args=(host, port))
        threads.append(thread)
        thread.start()

    
    for thread in threads:
        thread.join()

    print("\n[+] Scan complete.\n")


if __name__ == "__main__":
    
    target_host = "127.0.0.1"   
    start = 1
    end = 1000

    run_port_scanner(target_host, start, end)
