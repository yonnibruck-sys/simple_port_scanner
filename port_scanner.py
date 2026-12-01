import socket as sc
import time
import argparse
parser = argparse.ArgumentParser(description="Simple port scanner")
parser.add_argument("host")
parser.add_argument("-s", "--start", type=int, default=1)
parser.add_argument("-e", "--end", type=int, default=1024)
args = parser.parse_args()
host = args.host
port_s = args.start
port_e = args.end

def scan_port(host, port):
    s = sc.socket(sc.AF_INET, sc.SOCK_STREAM)
    s.settimeout(0.5)
    result = s.connect_ex((host, port))
    s.close()
    if result == 0:
        return True
    else:
        return False
start_time = time.time()
open_ports = []
for port in range(port_s, port_e + 1):
    if scan_port(host, port):
        open_ports.append(port)
        print(f"Port {port} is open")
with open("results.txt", "w") as f:
    for p in open_ports:
        f.write(f"Port {p} is open\n")
    if len(open_ports) == 0:
        f.write(f"There is no open port\n")

print(f"Time taken: {round(time.time() - start_time, 2)} seconds")
