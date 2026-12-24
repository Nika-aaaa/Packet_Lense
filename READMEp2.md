# PacketLens | Windows Packet Sniffer

PacketLens is a Python command-line tool for inspecting live IP traffic on a Windows computer. It uses PyDivert and WinDivert in passive capture mode so packets can continue to their destinations.

## What it displays

- Source and destination IP addresses
- Protocol names for TCP, UDP, ICMP, ICMPv6, ESP, AH and OSPF, with a numeric fallback for unknown protocols
- Up to 50 bytes of payload per packet, displayed as raw bytes

## Run on Windows

Install Python with the Windows Python launcher. Open PowerShell in the project directory and install the dependency in a virtual environment.

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Open PowerShell **as Administrator**, return to the project directory and start capture.

```powershell
.\.venv\Scripts\python.exe windows_sniffer.py
```

Generate traffic by opening a website. Press **Ctrl+C** to stop. If you get a permission error, check that the terminal is running as Administrator.

## Example output

Illustrative packet with no payload

```text
--- Packet Captured ---
Source IP: 192.0.2.10
Destination IP: 198.51.100.20
Protocol: TCP
Payload (truncated): b''
```

## Scope and privacy

The script monitors local IP traffic and prints results to the terminal. It does not save capture files, decrypt traffic or generate intrusion alerts. The filter matches all packets visible to the capture handle, so a busy connection can produce more output than the terminal can display.

Use only on systems you are authorized to monitor. Even a short payload can expose private data. Redact addresses and payloads before sharing screenshots.

[PyDivert API reference](https://ffalcinelli.github.io/pydivert/v3.0.0/pydivert.html)
