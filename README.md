# 📡 Mini Wireshark (CLI)

![Python](https://img.shields.io/badge/Python-3.12+-blue?logo=python&logoColor=white)
![Scapy](https://img.shields.io/badge/Scapy-Packet%20Capture-success)
![Platform](https://img.shields.io/badge/Platform-Linux%20%7C%20Windows%20%7C%20macOS-orange)
![License](https://img.shields.io/badge/License-MIT-blue)

A lightweight command-line network packet analyzer built entirely in Python.

Mini Wireshark captures live network traffic, parses packets, displays protocol information in real time, and exports captured packets to CSV and PCAP formats for later analysis in Wireshark.

---

# ✨ Features

- Live packet sniffing
- Berkeley Packet Filter (BPF) support
- IPv4 packet parsing
- TCP/UDP/ICMP protocol detection
- Real-time colored terminal output
- Export packets to PCAP
- Export packet metadata to CSV
- Modular architecture
- Cross-platform support (Linux, Windows, macOS)

---

# 🛠 Tech Stack

| Component | Technology |
|-----------|------------|
| Language | Python 3.12+ |
| Packet Capture | Scapy |
| CLI | argparse |
| Terminal Colors | colorama |
| File Export | csv |
| PCAP Export | Scapy wrpcap |

---

# 📂 Project Structure

```text
mini-wireshark/
│
├── main.py
├── capture.py
├── parser.py
├── exporter.py
├── utils.py
├── requirements.txt
├── README.md
├── .gitignore
├── LICENSE
│
├── output/
│   ├── captures/
│   └── logs/
│
└── screenshots/
```

---

# ⚙️ Installation

## 1. Clone the repository

```bash
git clone https://github.com/apoorva5ingh/mini-wireshark.git

cd mini-wireshark
```

---

## 2. Create Virtual Environment

### Linux / macOS

```bash
python3 -m venv venv

source venv/bin/activate
```

### Windows

```bash
python -m venv venv

venv\Scripts\activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

# 📦 Requirements

Python 3.12+

Required libraries

```
scapy
colorama
```

or simply

```bash
pip install -r requirements.txt
```

---

# 🚀 Usage

> Packet sniffing requires Administrator/root privileges.

### Capture all packets

```bash
python main.py
```

---

### Capture on a specific interface

```bash
python main.py --interface eth0
```

---

### Capture only TCP packets

```bash
python main.py --filter "tcp"
```

---

### Capture HTTP Traffic

```bash
python main.py --filter "tcp port 80"
```

---

### Capture HTTPS Traffic

```bash
python main.py --filter "tcp port 443"
```

---

### Capture ICMP Packets

```bash
python main.py --filter "icmp"
```

---

### Stop after 100 packets

```bash
python main.py --count 100
```

---

### Export to CSV

```bash
python main.py --csv
```

---

### Export to PCAP

```bash
python main.py --pcap
```

---

### Export both CSV and PCAP

```bash
python main.py --csv --pcap
```

---

# 📊 Supported Protocols

- Ethernet
- IPv4
- TCP
- UDP
- ICMP
- ARP

---

# 📤 Output

Generated files are stored inside

```text
output/

├── captures/
│   ├── packets.csv
│   └── packets.pcap
│
└── logs/
```

---

# 🏗 Architecture

```
             Network Interface
                    │
                    ▼
            Packet Capture Engine
                    │
                    ▼
             Protocol Parser
                    │
        ┌───────────┴───────────┐
        ▼                       ▼
 Terminal Output         Export Engine
                          │
                ┌─────────┴─────────┐
                ▼                   ▼
              CSV                 PCAP
```

---

# 📸 Screenshots

<img width="1920" height="1077" alt="Screenshot_20260713_145653" src="https://github.com/user-attachments/assets/08489e51-1003-4458-ad5b-0738a8b8eecb" />


```
screenshots/
```

Example

```
screenshots/
├── capture.png
├── export.png
└── filter.png
```

Then add them like this




---

# 📈 Future Improvements

- IPv6 support
- DNS parser
- HTTP parser
- TLS handshake detection
- Live packet statistics
- Packet rate monitoring
- Multithreading
- Async packet writer
- Bandwidth monitoring
- Cython optimization
- GUI version
- Docker support

---

# 🤝 Contributing

Contributions are welcome.

1. Fork the repository
2. Create a feature branch

```bash
git checkout -b feature-name
```

3. Commit changes

```bash
git commit -m "Add feature"
```

4. Push

```bash
git push origin feature-name
```

5. Open a Pull Request

---

# 📄 License

This project is licensed under the MIT License.

---

# 👨‍💻 Author

**Apoorva Deep Singh**

B.Tech Computer Science Engineering

GitHub: https://github.com/apoorva5ingh

LinkedIn: https://www.linkedin.com/in/apoorvasingh24/

---

## ⭐ Support

If you found this project useful, consider giving it a ⭐ on GitHub.
