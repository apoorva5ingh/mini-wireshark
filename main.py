import argparse
import sys
import signal
from datetime import datetime
from colorama import Fore, Style

from utils import setup_directories, setup_logging, print_banner
from capture import CaptureEngine
from exporter import Exporter

# Global engine reference for signal handling
engine = None

def graceful_shutdown(sig, frame):
    """Catches Ctrl+C to stop capture and export files cleanly."""
    print(Fore.RED + Style.BRIGHT + "\n\n[!] KeyboardInterrupt detected. Stopping capture...")
    
    if engine:
        print(Fore.YELLOW + "\n--- Capture Statistics ---")
        for key, value in engine.stats.items():
            print(f"{key}: {value}")
            
        if engine.exporter.use_pcap:
            print(Fore.CYAN + f"\nSaving PCAP to {engine.exporter.pcap_filename}...")
            engine.exporter.save_pcap(engine.captured_packets)
            
        if engine.exporter.use_csv:
            print(Fore.CYAN + f"CSV saved to {engine.exporter.csv_filename}")
            
    print(Fore.GREEN + "\nShutdown complete. Goodbye!")
    sys.exit(0)

def main():
    # Setup Signal Handler for Graceful Exit
    signal.signal(signal.SIGINT, graceful_shutdown)

    # CLI Arguments
    parser = argparse.ArgumentParser(description="Mini Wireshark - Live Packet Analyzer")
    parser.add_argument("--interface", type=str, default=None, help="Network interface to listen on")
    parser.add_argument("--filter", type=str, default="", help="BPF filter string (e.g., 'tcp port 80')")
    parser.add_argument("--count", type=int, default=0, help="Number of packets to capture (0 = infinite)")
    parser.add_argument("--csv", action="store_true", help="Export packet metadata to CSV")
    parser.add_argument("--pcap", action="store_true", help="Export raw packets to PCAP")
    
    args = parser.parse_args()

    # Initialization
    setup_directories()
    logger = setup_logging()
    print_banner()

    start_time = datetime.now().strftime('%Y%m%d_%H%M%S')
    exporter = Exporter(args.csv, args.pcap, start_time)

    # Boot the Engine
    global engine
    engine = CaptureEngine(args.interface, args.filter, args.count, exporter, logger)
    
    iface_display = args.interface if args.interface else 'System Default'
    print(Fore.WHITE + Style.BRIGHT + f"[*] Listening on Interface: {iface_display}")
    print(Fore.WHITE + Style.BRIGHT + f"[*] BPF Filter: '{args.filter}'")
    print(Fore.WHITE + Style.BRIGHT + f"[*] Exporting CSV: {args.csv} | PCAP: {args.pcap}")
    print(Fore.RED + Style.BRIGHT + "[*] Press Ctrl+C to stop capture gracefully.\n")
    
    # Start Sniffing
    engine.start()

    # If count is reached without Ctrl+C
    graceful_shutdown(None, None)

if __name__ == "__main__":
    main()