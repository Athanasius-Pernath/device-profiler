import os

from dp.sources import KismetSource

source = KismetSource(
    host="http://10.50.0.1:2501", # http://10.50.0.1:2501
    api_key=os.environ["KISMET_API_KEY"]
)
devices = source.fetch_devices()
print(f"Response type: {type(devices)}")
print(f"Devices found: {len(devices)}")
print(f"Response: {devices}")
fields = set()

for device in devices:
    fields.update(device.keys())

for field in sorted(fields):
    print(field)


