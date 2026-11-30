# Day 1 – Linux Basics and Nmap

## 1. Topics Covered
- Basic Linux commands
- Introduction to Nmap
- Port scanning
- Service detection

## 2. Linux Commands Practiced

| Command | Purpose |
|---|---|
| `pwd` | Shows the current directory |
| `whoami` | Displays the current user |
| `ls -la` | Lists all files, including hidden files |
| `uname -a` | Displays system information |
| `ip addr` | Shows network interfaces and IP addresses |

## 3. Nmap Commands Practiced

```bash
nmap 127.0.0.1
nmap -sV 127.0.0.1
```

- `nmap` – Scans network ports.
- `-sV` – Detects service versions.
- `127.0.0.1` – Refers to my own computer (localhost).

## 4. Key Concepts Learned
- **Port:** A communication endpoint.
- **Open Port:** A port accepting connections.
- **Closed Port:** A port that is reachable but has no service listening.
- **Service Detection:** Identifies services running on open ports.

## 5. Scan Result
Scanned my own computer using Nmap. The scan reported all 1000 scanned TCP ports as closed, with no open services detected.

## 6. Learning Outcome
Learned basic Linux commands and understood how to perform a basic Nmap scan and service detection on localhost.
