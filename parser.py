from scapy.all import IP, TCP, UDP, ICMP, ARP, Ether
from datetime import datetime
from colorama import Fore

def parse_packet(packet, packet_count):
    """Decodes packet layers and returns a structured dictionary."""
    timestamp = datetime.fromtimestamp(float(packet.time)).strftime('%Y-%m-%d %H:%M:%S.%f')[:-3]
    
    # Default Base Data
    parsed_data = {
        "Packet Number": packet_count,
        "Timestamp": timestamp,
        "Source MAC": packet[Ether].src if packet.haslayer(Ether) else "N/A",
        "Destination MAC": packet[Ether].dst if packet.haslayer(Ether) else "N/A",
        "Source IP": "N/A",
        "Destination IP": "N/A",
        "Protocol": "Unknown",
        "Source Port": "N/A",
        "Destination Port": "N/A",
        "Length": len(packet),
        "TTL": "N/A",
        "Flags": "N/A",
        "Color": Fore.WHITE
    }

    # Layer 3 - Network
    if packet.haslayer(IP):
        parsed_data["Source IP"] = packet[IP].src
        parsed_data["Destination IP"] = packet[IP].dst
        parsed_data["TTL"] = packet[IP].ttl

    # Layer 4 - Transport & Specific Protocols
    if packet.haslayer(TCP):
        parsed_data["Protocol"] = "TCP"
        parsed_data["Source Port"] = packet[TCP].sport
        parsed_data["Destination Port"] = packet[TCP].dport
        parsed_data["Flags"] = str(packet[TCP].flags)
        parsed_data["Color"] = Fore.GREEN
    elif packet.haslayer(UDP):
        parsed_data["Protocol"] = "UDP"
        parsed_data["Source Port"] = packet[UDP].sport
        parsed_data["Destination Port"] = packet[UDP].dport
        parsed_data["Color"] = Fore.CYAN
    elif packet.haslayer(ICMP):
        parsed_data["Protocol"] = "ICMP"
        parsed_data["Color"] = Fore.MAGENTA
    elif packet.haslayer(ARP):
        parsed_data["Protocol"] = "ARP"
        parsed_data["Color"] = Fore.YELLOW

    return parsed_data

def format_terminal_output(data):
    """Formats the structured data into a colored string for the terminal."""
    return (f"{data['Color']}[{data['Packet Number']}] {data['Timestamp']} | "
            f"{data['Protocol']:<5} | {data['Source IP']}:{data['Source Port']} -> "
            f"{data['Destination IP']}:{data['Destination Port']} | Len: {data['Length']}")