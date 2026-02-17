import io
from scapy.all import rdpcap, PcapReader


def parse_pcap(raw_bytes: bytes) -> dict:
    """Parse raw PCAP bytes and return a summary dict."""
    packets = rdpcap(io.BytesIO(raw_bytes))

    summary = {
        "total_packets": len(packets),
        "protocols": {},
        "conversations": [],
        "packet_details": [],
    }

    seen_convos = set()

    for pkt in packets[:500]:  # Cap at 500 packets for LLM context
        proto = pkt.lastlayer().name
        summary["protocols"][proto] = summary["protocols"].get(proto, 0) + 1

        if pkt.haslayer("IP"):
            src = pkt["IP"].src
            dst = pkt["IP"].dst
            convo = tuple(sorted([src, dst]))
            if convo not in seen_convos:
                seen_convos.add(convo)
                summary["conversations"].append({"src": convo[0], "dst": convo[1]})

        summary["packet_details"].append(pkt.summary())

    return summary
