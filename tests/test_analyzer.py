import pytest

from dp.models import DeviceTrail
from dp.analyzer import DeviceAnalyzer


def test_calculate_rates():

    previous = DeviceTrail(
        mac="02:00:00:00:00:01",
        manufacturer="Unknown",
        device_type="Wifi Client",
        total_packets=100,
        data_packets=80,
        total_bytes=5000,
        timestamp=0
    )

    current = DeviceTrail(
        mac="02:00:00:00:00:01",
        manufacturer="Unknown",
        device_type="Wifi Client",
        total_packets=200,
        data_packets=130,
        total_bytes=15000,
        timestamp=10
    )

    analyzer = DeviceAnalyzer()
    result = analyzer.calculate_rates(previous, current)

    assert result["packet_rate"] == pytest.approx(10)
    assert result["data_rate"] == pytest.approx(1000)
    assert result["average_packet_size"] == pytest.approx(200)
