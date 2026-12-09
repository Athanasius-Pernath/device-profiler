from statistics import mean, median, pstdev

from scapy.layers.l2 import Ether, ARP
from scapy.layers.inet import IP, TCP, UDP
from scapy.layers.inet6 import IPv6
from scapy.layers.dns import DNS

from dp.models import DeviceFingerprint
from dp.pcap_source import PCAPSource


class FeatureExtractor:

    def from_source(self, source: PCAPSource, device_id: str ) -> DeviceFingerprint:
        list_packet_size: list[int] = []
        list_timestamp: list[float] = []

        destination_ips: set[str] = set()
        destination_ports: set[int] = set()

        outgoing = 0
        tcp_count = 0
        udp_count = 0
        dns_count = 0
        arp_count = 0

        for packet in source.iter_device_packets():
            list_packet_size.append(len(packet))
            list_timestamp.append(float(packet.time))
            tcp_count += int(TCP in packet)
            udp_count += int(UDP in packet)
            dns_count += int(DNS in packet)
            arp_count += int(ARP in packet)

            if packet[Ether].src.lower() == source.mac_address:
                outgoing += 1
                if IP in packet:
                    destination_ips.add(packet[IP].dst)
                elif IPv6 in packet:
                    destination_ips.add(packet[IPv6].dst)
                if TCP in packet:
                    destination_ports.add(packet[TCP].dport)
                elif UDP in packet:
                    destination_ports.add(packet[UDP].dport)

        count = len(list_packet_size)
        if count < 2:
            raise ValueError("Not enough packets")

        list_timestamp.sort()
        intervals = [
            current - previous
            for previous, current in zip(
                list_timestamp, list_timestamp[1:]
            )
        ]
        features = {
            "mean_packet_size": mean(list_packet_size),
            "median_packet_size": median(list_packet_size),
            "packet_size_std": pstdev(list_packet_size),
            "outgoing_ratio": outgoing / count,
            "tcp_ratio": tcp_count / count,
            "udp_ratio": udp_count / count,
            "dns_ratio": dns_count / count,
            "arp_ratio": arp_count / count,
            "unique_destination_ips": len(destination_ips),
            "unique_destination_ports": len(destination_ports),
            "median_inter_packet_interval": median(intervals)
        }

        return DeviceFingerprint( device_id=device_id, packet_count=count, features=features )
