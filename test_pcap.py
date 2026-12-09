from pathlib import Path

from dp.pcap_source import PCAPSource
from dp.analyzer import DeviceAnalyzer


source = PCAPSource(
    path=Path("data/captures_IoT-Sentinel/TP-LinkPlugHS100/Setup-A-1-STA.pcap"),
    mac_address="50:c7:bf:00:fc:a3"
    )

trails = source.read_trails(interval=5)
analyzer = DeviceAnalyzer()

for previous, current in zip(trails, trails[1:]):
    rates = analyzer.calculate_rates(previous, current)
    print(rates)
