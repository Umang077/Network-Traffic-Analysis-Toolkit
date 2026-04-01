from packet_sniffer import start_sniffing
from packet_parser import *
from latency_monitor import track_latency
from routing_analyzer import analyze_route
from logger import log_event


def main():

    for raw_data in start_sniffing():

        eth_proto, data = parse_ethernet_frame(raw_data)

        if eth_proto == 8:  # IPv4

            proto, src, target, data = parse_ipv4_packet(data)

            if proto == 6:  # TCP

                src_port, dest_port, payload = parse_tcp_segment(data)

                latency = track_latency(src, target)

                routing_issue = analyze_route(src, target)

                print(f"\nTCP Packet: {src}:{src_port} -> {target}:{dest_port}")

                if latency:
                    print(f"Latency: {latency:.4f}s")

                if routing_issue:
                    print(routing_issue)

                log_event(
                    f"{src}:{src_port} -> {target}:{dest_port}"
                )


if __name__ == "__main__":
    main()