# Basic Network Sniffer (CodeAlpha Cyber Security Internship - Task 1)

A lightweight Python-based Network Packet Sniffer built using the `Scapy` library to capture and analyze live network traffic in real time.

## Features
- Captures live IP packets across the network interface.
- Identifies **Source IP** and **Destination IP** addresses.
- Detects network protocols (**TCP**, **UDP**, **ICMP**).
- Displays a snippet of the packet **Payload** (data) when available.

## Prerequisites
- Python 3.x
- Scapy (`sudo apt install python3-scapy`)

## How to Run
```bash
sudo python3 network_sniffer.py

