import pytest

from pathlib import Path

from dp.pcap_source import PCAPSource

def test_iter_pcap():
    source = PCAPSource(
        path=Path("data/captures_IoT-Sentinel/TP-LinkPlugHS100/Setup-A-1-STA.pcap"),
        mac_address="50:c7:bf:00:fc:a3")
    packet_count = 0
    for packet in source.iter_device_packets():
        packet_count += 1

    assert packet_count == 82
