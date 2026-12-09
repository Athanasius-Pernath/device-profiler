import pytest

from dp.models import DeviceFingerprint
from dp.comparator import DeviceComparator

def test_identical_fingerprints():

    first = DeviceFingerprint(
        device_id="first_device",
        packet_count=100,
        features={
            "mean_packet_size": 100,
            "tcp_ratio": 0.5
        }
    )

    second = DeviceFingerprint(
        device_id="second_device",
        packet_count=100,
        features={
            "mean_packet_size": 100,
            "tcp_ratio": 0.5
        }
    )

    comparator = DeviceComparator()

    assert comparator.compare(first, second) == 1.0


def test_different_fingerprints():

    first = DeviceFingerprint(
        device_id="first_device",
        packet_count=100,
        features={"mean_packet_size": 100}
    )

    second = DeviceFingerprint(
        device_id="second_device",
        packet_count=100,
        features={"mean_packet_size": 200}
    )

    comparator = DeviceComparator()

    assert comparator.compare(first, second) == pytest.approx(0.5)
