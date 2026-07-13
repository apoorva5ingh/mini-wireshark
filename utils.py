import logging
import os
from datetime import datetime
from colorama import init, Fore, Style

# Initialize colorama for cross-platform terminal colors
init(autoreset=True)

def setup_directories():
    """Creates output directories if they don't exist."""
    os.makedirs("output/captures", exist_ok=True)
    os.makedirs("output/logs", exist_ok=True)

def setup_logging():
    """Configures application logging."""
    log_filename = f"output/logs/mini_wireshark_{datetime.now().strftime('%Y%m%d_%H%M%S')}.log"
    logging.basicConfig(
        filename=log_filename,
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )
    return logging.getLogger(__name__)

def print_banner():
    """Prints ASCII banner for the CLI."""
    print(Fore.CYAN + Style.BRIGHT + """
======================================================
               MINI WIRESHARK (CLI)  - by apoorv singh             
======================================================
    """)