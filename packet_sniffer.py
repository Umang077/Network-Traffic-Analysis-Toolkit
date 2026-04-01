import socket

def start_sniffing():
    try:
        sniffer = socket.socket(
            socket.AF_PACKET,
            socket.SOCK_RAW,
            socket.ntohs(3)
        )

        print("[INFO] Packet sniffing started...\n")

        while True:
            raw_data, addr = sniffer.recvfrom(65535)
            yield raw_data

    except PermissionError:
        print("Run with sudo/root privileges.")