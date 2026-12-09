from _collections_abc import Iterator
from pathlib import Path

from scapy.layers.l2 import Ether
from scapy.packet import Packet
from scapy.utils import PcapReader

from dp.models import DeviceTrail

class PCAPSource:

    def __init__(self, path: Path, mac_address: str):
        self.path = path
        self.mac_address = mac_address.lower()
    
    def iter_device_packets(self) -> Iterator[Packet]:
        with PcapReader(str(self.path)) as reader:
            for packet in reader:
                # TODO allow parsing packets not ether layer, eg. zigbee
                # https://scapy.readthedocs.io/en/latest/api/scapy.layers.dot15d4.html
                if Ether not in packet: # no Ethernet layer -> ignore
                    continue
                eth = packet[Ether]
                
                if self.mac_address in ( eth.src.lower(), eth.dst.lower() ):
                    yield packet

    # testing out how to store conversation to figure out at what time device was active
    # may be used to build a timeline of activity
    def read_trails(self, interval: float=5.0) -> list[DeviceTrail]:
        if interval <= 0:
            raise ValueError("Interval must be more than 0")
        trails = []
        total_packets = 0
        total_bytes = 0
        start_time: float | None = None
        last_time: float | None = None
        next_snapshot: float | None  = None

        def snapshot(timestamp: float) -> DeviceTrail:
            return DeviceTrail(
                mac=self.mac_address,
                manufacturer=None,
                device_type=None,
                total_packets=total_packets,
                data_packets=total_packets,
                total_bytes=total_bytes,
                timestamp=timestamp
            )

        with PcapReader(str(self.path)) as reader:
            # cumulates packets to calculate total packets and bytes send by or to this mac
            for packet in reader:
                if Ether not in packet:
                    raise ValueError("Only Ethernet captures are supported")
                timestamp = float(packet.time)

                if last_time is not None and timestamp < last_time:
                    raise ValueError("Packets are not chronological or timestamp is bad")

                if start_time is None:
                    start_time = timestamp
                    next_snapshot = timestamp + interval
                    trails.append(snapshot(timestamp))

                while next_snapshot is not None and timestamp > next_snapshot:
                    trails.append(snapshot(next_snapshot))
                    next_snapshot += interval

                last_time = timestamp
                ethernet = packet[Ether]
                # skip packets that are not sent from or to the MAC
                if self.mac_address not in ( ethernet.src.lower(), ethernet.dst.lower() ):
                    continue

                total_packets += 1
                total_bytes += len(packet)

        if total_packets == 0:
            raise ValueError("No matching device packets found")

        if last_time is not None and last_time > trails[-1].timestamp:
            trails.append(snapshot(last_time))

        return trails
