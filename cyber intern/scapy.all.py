from scapy.all import sniff, IP, TCP, UDP

def packet_callback(packet):
    if IP in packet:
        ip_layer = packet[IP]
        print(f"\n[+] New Packet:")
        print(f"    From: {ip_layer.src}")
        print(f"    To:   {ip_layer.dst}")
        
        if TCP in packet:
            print("    Protocol: TCP")
            print(f"    Payload: {bytes(packet[TCP].payload)}")
        elif UDP in packet:
            print("    Protocol: UDP")
            print(f"    Payload: {bytes(packet[UDP].payload)}")
        else:
            print("    Protocol: Other")

# Start sniffing (root/admin rights may be required)
print("Sniffing started... Press CTRL+C to stop.")
sniff(filter="ip", prn=packet_callback, store=False)
