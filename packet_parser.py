import struct
import socket

def parse_ethernet_frame(data):
    dest_mac, src_mac, proto = struct.unpack('!6s6sH', data[:14])
    return socket.htons(proto), data[14:]


def parse_ipv4_packet(data):
    version_header_length = data[0]
    header_length = (version_header_length & 15) * 4

    ttl, proto, src, target = struct.unpack(
        '!8xBB2x4s4s', data[:20]
    )

    return proto, ipv4(src), ipv4(target), data[header_length:]


def parse_tcp_segment(data):
    src_port, dest_port, sequence, acknowledgment, offset_reserved_flags = struct.unpack(
        '!HHLLH', data[:14]
    )

    offset = (offset_reserved_flags >> 12) * 4

    return src_port, dest_port, data[offset:]


def ipv4(addr):
    return '.'.join(map(str, addr))