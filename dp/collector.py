import time

from dp.sources import DeviceSource
from dp.models import DeviceTrail


class DataCollector:

    def __init__(self, source: DeviceSource):
        self.source = source

    def collect(self) -> list[DeviceTrail]:
        raw_devices = self.source.fetch_devices()
        timestamp = time.time()

        return [ DeviceTrail.from_kismet(device, timestamp) for device in raw_devices ]

    def collect_periodic(self, samples: int = 10, interval: float = 5.0) -> list[DeviceTrail]:
        trails = []
        for i in range(samples):
            trails.extend(self.collect())
            if i < samples - 1:
                time.sleep(interval)
        return trails
