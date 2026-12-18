from scapy.all import sniff, IP, TCP, UDP, ICMP, Raw

def packet_callback(packet):
    if IP in packet:
        src_ip = packet[IP].src
        dst_ip = packet[IP].dst
        proto_num = packet[IP].proto

        if proto_num == 6:
            protocol = "TCP"
        elif proto_num == 17:
            protocol = "UDP"
        elif proto_num == 1:
            protocol = "ICMP"
        else:
            protocol = f"Other ({proto_num})"

        print(f"\n[+] Packet Captured: {src_ip}  -->  {dst_ip} | Protocol: {protocol}")

        if packet.haslayer(Raw):
            payload = packet[Raw].load
            print(f"    Payload (Data): {payload[:50]}")

print("Starting Network Sniffer... (Press Ctrl+C to stop)")
sniff(prn=packet_callback, store=False)
