from scapy.all import sniff
from parser import parse_packet, format_terminal_output

class CaptureEngine:
    def __init__(self, interface, bpf_filter, count, exporter, logger):
        self.interface = interface
        self.bpf_filter = bpf_filter
        self.count = count
        self.exporter = exporter
        self.logger = logger
        
        self.packet_count = 0
        self.captured_packets = []
        self.stats = {"Total": 0, "TCP": 0, "UDP": 0, "ICMP": 0, "ARP": 0, "Other": 0}

    def _packet_handler(self, packet):
        """Callback function executed for every sniffed packet."""
        self.packet_count += 1
        self.stats["Total"] += 1
        
        parsed = parse_packet(packet, self.packet_count)
        
        # Update Stats
        proto = parsed["Protocol"]
        if proto in self.stats:
            self.stats[proto] += 1
        else:
            self.stats["Other"] += 1

        # Print to Terminal
        print(format_terminal_output(parsed))
        
        # Handle Exports
        if self.exporter.use_csv:
            self.exporter.write_csv_row(parsed)
        if self.exporter.use_pcap:
            self.captured_packets.append(packet)

    def start(self):
        """Starts the scapy sniffer."""
        self.logger.info(f"Starting capture on {self.interface} with filter '{self.bpf_filter}'")
        try:
            sniff(
                iface=self.interface,
                filter=self.bpf_filter,
                prn=self._packet_handler,
                count=self.count,
                store=False  # Keep memory usage low; packets are appended manually if PCAP is needed
            )
        except Exception as e:
            self.logger.error(f"Capture error: {e}")
            print(f"\n[!] Error during capture: {e}")