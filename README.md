# SANGHARSH-RECON — SHREYA AI

A Python toolkit for **passive network information**, local system diagnostics, file hashing, and developer utilities.

> Status: starter scaffold / under development. Only use these tools on systems and domains you own or are authorized to assess.

## Features
- Domain and DNS information lookup
- SSL certificate inspection
- Website title and metadata inspection
- `security.txt` discovery
- Local network-interface overview
- SHA-256 file hashing

## Requirements
- Python 3.9+
- Internet connection for domain and website lookups

## Install (Termux)
```bash
pkg update -y
pkg install python git -y
git clone https://github.com/YOUR-USERNAME/SANGHARSH-RECON.git
cd SANGHARSH-RECON
python -m pip install -r requirements.txt
python main.py
```

## Run
```bash
python main.py
```

## Safety
This project performs basic, non-invasive lookups. It does not exploit systems, bypass access controls, or perform vulnerability attacks. Get permission before testing systems you do not own.

## Project layout
```text
SANGHARSH-RECON/
├── main.py
├── requirements.txt
├── setup.sh
├── .gitignore
└── shreya_ai/
    ├── __init__.py
    └── modules/
        ├── __init__.py
        ├── network_tools.py
        ├── website_tools.py
        ├── system_tools.py
        └── file_tools.py
```

## Developer
SANGHARSH PUNDAGE
