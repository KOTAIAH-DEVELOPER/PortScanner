import socket
import time
from concurrent.futures import ThreadPoolExecutor, as_completed

def scan_port(target, port, timeout):
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(timeout)

    try:
        result = sock.connect_ex((target, port))

        if result == 0:
            return port, "OPEN"

        return port, "CLOSED"

    except socket.error:
        return port, "ERROR"

    finally:
        sock.close()


def main():
    print("=" * 50)
    print("        PYTHON TCP PORT SCANNER")
    print("=" * 50)

    target = input("Enter IP address or hostname: ")

    try:
        target_ip = socket.gethostbyname(target)
    except socket.gaierror:
        print("Invalid hostname or IP address.")
        return

    try:
        start_port = int(input("Enter start port: "))
        end_port = int(input("Enter end port: "))
        threads = int(input("Number of threads (default 50): ") or 50)
    except ValueError:
        print("Please enter valid numbers.")
        return

    if start_port < 1 or end_port > 65535 or start_port > end_port:
        print("Invalid port range. Use 1-65535.")
        return

    timeout = 0.5

    print(f"\nTarget: {target}")
    print(f"IP Address: {target_ip}")
    print(f"Ports: {start_port}-{end_port}")
    print(f"Threads: {threads}")

    print("\nScanning...\n")

    start_time = time.time()
    open_ports = []

    with ThreadPoolExecutor(max_workers=threads) as executor:

        futures = [
            executor.submit(scan_port, target_ip, port, timeout)
            for port in range(start_port, end_port + 1)
        ]

        for future in as_completed(futures):
            port, status = future.result()

            if status == "OPEN":
                open_ports.append(port)
                print(f"[+] Port {port}: OPEN")

    end_time = time.time()

    print("\n" + "=" * 50)
    print("SCAN COMPLETE")
    print("=" * 50)

    if open_ports:
        open_ports.sort()

        print("\nOpen ports:")
        for port in open_ports:
            print(f"  {port}")

    else:
        print("\nNo open TCP ports found.")

    print(f"\nScan time: {end_time - start_time:.2f} seconds")


if __name__ == "__main__":
    main()