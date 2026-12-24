import pydivert

PROTOCOLS = {
    1: "ICMP",
    6: "TCP",
    17: "UDP",
    50: "ESP",
    51: "AH",
    58: "ICMPv6",
    89: "OSPF",
}

def main():
    print("Starting the basic network sniffer on Windows...")
    print("Press Ctrl+C to stop the sniffer.")

    
    try:
        with pydivert.WinDivert("true") as sniffer:

            while True:
                try:
                    
                    packet = sniffer.recv()

                    protocol_number = packet.protocol if isinstance(packet.protocol, int) else packet.protocol[0]
                    protocol_name = PROTOCOLS.get(protocol_number, f"Unknown ({protocol_number})")

                    print("\n--- Packet Captured ---")
                    print(f"Source IP: {packet.src_addr}")
                    print(f"Destination IP: {packet.dst_addr}")
                    print(f"Protocol: {protocol_name}")
                    print(f"Payload (truncated): {packet.payload[:50]}")

                except KeyboardInterrupt:
                    print("\nStopping the sniffer...")
                    break
    except PermissionError:
        print("You need to run this script as an administrator!")

if __name__ == "__main__":
    main()
