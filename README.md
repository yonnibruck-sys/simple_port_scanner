# Simple Port Scanner

A lightweight TCP port scanner written in Python using only the standard library (`socket`, `argparse`, `time`).
It checks a range of ports on a host, prints the open ones, saves them to `results.txt`, and reports how long the scan took.

> ⚠️ **Disclaimer:** Use this tool only on machines and networks you own or have explicit permission to test (your own computer, a home lab, or authorized lab environments such as TryHackMe). Scanning systems without permission may be illegal.

## Features
- TCP connect scan using `socket.connect_ex`
- Custom port range from the command line (`argparse`)
- Saves open ports to `results.txt`
- Shows total scan time

## Requirements
- Python 3.x (no external packages needed)

## Usage
```bash
python port_scanner.py <host> [-s START] [-e END]
```

| Argument | Description | Default |
|----------|-------------|---------|
| `host` | Target IP address or hostname (required) | — |
| `-s`, `--start` | First port to scan | `1` |
| `-e`, `--end` | Last port to scan | `1024` |

Show help:
```bash
python port_scanner.py -h
```

## Example
Start a local test server in one terminal:
```bash
python -m http.server 8000
```

Scan it from another terminal:
```bash
python port_scanner.py 127.0.0.1 -s 7990 -e 8010
```

Output:
```
Port 8000 is open
Time taken: 10.15 seconds
```

`results.txt`:
```
Port 8000 is open
```

## How it works
1. For each port in the range, a new TCP socket is created.
2. `connect_ex((host, port))` tries to connect and returns `0` if the connection succeeds (port open), or an error code otherwise (closed or filtered).
3. A short timeout (0.5s) keeps the scan from hanging on ports that don't respond.
4. Open ports are collected in a list and written to `results.txt`.

## What I learned
- How TCP connections work at the socket level and what an "open port" means in practice
- The difference between `connect()` (raises an exception) and `connect_ex()` (returns an error code)
- Building a real command-line tool with `argparse`, like nmap or gobuster
- Why timeouts matter, and why scanning closed ports can be slow

## Future improvements
- Multithreading to speed up scans
- Service name detection (e.g. 22 → ssh, 80 → http)
- Banner grabbing
- Scanning multiple hosts or a subnet

## Author
[yonnibruck-sys](https://github.com/yonnibruck-sys)
