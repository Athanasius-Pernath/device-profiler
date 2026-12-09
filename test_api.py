import os
from kismet_rest import Devices

client = Devices(
    host_uri="http://10.50.0.1:2501",
    apikey=os.environ["KISMET_API_KEY"]
)

print("API key supported:", hasattr(client, "set_apikey"))
print("Cookie names:", list(client.session.cookies.get_dict()))

devices = list(client.all(ts=0))

print(f"Found {len(devices)} devices")
