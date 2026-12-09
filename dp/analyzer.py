from dp.models import DeviceTrail


class DeviceAnalyzer:

    def calculate_rates(self, previous: DeviceTrail, current: DeviceTrail) -> dict[str, float]:
        if previous.mac != current.mac:
            raise ValueError("Trails belong to different devices")
        elapsed = current.timestamp - previous.timestamp
        if elapsed <= 0:
            raise ValueError("Invalid observation interval")

        packets = current.total_packets - previous.total_packets
        data_packets = current.data_packets - previous.data_packets
        data_bytes = current.total_bytes - previous.total_bytes

        if min(packets, data_packets, data_bytes) < 0:
            raise ValueError("Device counters have decreased")

        return {
            "packet_rate": packets / elapsed,
            "data_rate": data_bytes / elapsed,
            "average_packet_size": (
                data_bytes / data_packets if data_packets else 0.0
            )
        }
