from scapy.utils import PcapReader
from scapy.layers.l2 import Ether
from scapy.layers.inet import IP, TCP, UDP, ICMP
from scapy.layers.inet6 import IPv6
from scapy.layers.dot11 import Dot11, RadioTap
from scapy.layers.dns import DNS


with PcapReader("data/captures_IoT-Sentinel/TP-LinkPlugHS100/Setup-A-1-STA.pcap") as reader:
    next(reader)
    next(reader)
    packet = next(reader)

    print(packet.summary())
    print(packet.layers())
    print(packet.time)
    print(len(packet))
    
    packet.show()
    print("-------------------------------")
    if Ether in packet:
       print(packet[Ether].src)
       print(packet[Ether].dst)

    if IP in packet:
        print(packet[IP].src)
        print(packet[IP].dst)
    
    if TCP in packet:
        print(packet[TCP].sport)
        print(packet[TCP].dport)
    
    if UDP in packet:
        print(packet[UDP].sport)
        print(packet[UDP].dport)
    
    if RadioTap in packet:
        print(packet[RadioTap].dBm_AntSignal)
