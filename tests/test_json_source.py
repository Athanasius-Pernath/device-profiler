import pytest
import time

from pathlib import Path
from dp.sources import JSONSource
from dp.models import DeviceTrail

def test_trail_from_json():
    source = JSONSource( Path("tests/fixtures/kismet_device_all_params.json") )
    timestamp = time.time()
    raw_devices = source.fetch_devices()
    if not raw_devices:
        print("No devices found from source: ", source)
        exit()
    for raw_device in source.fetch_devices():
        device = DeviceTrail.from_kismet(raw_device, timestamp)
        assert device.data_packets == 1200       


def test_trail_incomplete_json():
    source = JSONSource( Path("tests/fixtures/kismet_device_missing_params.json") )
    timestamp = time.time()
    raw_devices = source.fetch_devices()
    if not raw_devices:
        print("No devices found from source: ", source)
        exit()
    for raw_device in source.fetch_devices():
        with pytest.raises(KeyError):
            device = DeviceTrail.from_kismet(raw_device, timestamp)
 
