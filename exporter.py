import csv
from scapy.all import wrpcap

class Exporter:
    def __init__(self, use_csv, use_pcap, start_time):
        self.use_csv = use_csv
        self.use_pcap = use_pcap
        self.start_time = start_time
        
        self.csv_filename = f"output/captures/capture_{self.start_time}.csv"
        self.pcap_filename = f"output/captures/capture_{self.start_time}.pcap"
        
        if self.use_csv:
            self._init_csv()

    def _init_csv(self):
        """Initializes the CSV file with headers."""
        with open(self.csv_filename, mode='w', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            writer.writerow([
                "Packet Number", "Timestamp", "Source MAC", "Destination MAC", 
                "Source IP", "Destination IP", "Protocol", "Source Port", 
                "Destination Port", "Length", "TTL", "Flags"
            ])

    def write_csv_row(self, data):
        """Appends a single packet's data to the CSV."""
        if not self.use_csv:
            return
            
        with open(self.csv_filename, mode='a', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            writer.writerow([
                data["Packet Number"], data["Timestamp"], data["Source MAC"], 
                data["Destination MAC"], data["Source IP"], data["Destination IP"], 
                data["Protocol"], data["Source Port"], data["Destination Port"], 
                data["Length"], data["TTL"], data["Flags"]
            ])

    def save_pcap(self, packets):
        """Saves raw scapy packets to a PCAP file."""
        if not self.use_pcap or not packets:
            return
        wrpcap(self.pcap_filename, packets)