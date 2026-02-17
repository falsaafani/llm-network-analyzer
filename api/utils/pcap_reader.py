import io
from scapy.all import rdpcap


def read_pcap_from_bytes(raw: bytes):
    """Read packets from raw PCAP bytes."""
    return rdpcap(io.BytesIO(raw))
