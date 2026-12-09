import json
import requests

from abc import ABC, abstractmethod
from pathlib import Path
#from kismet_rest import Devices

class DeviceSource(ABC):
    """Abstract base class for device source (allow sources for testing)"""
    
    @abstractmethod
    def fetch_devices(self) -> list[dict]:
        raise NotImplementedError

class KismetSource(DeviceSource):
    """Device source using the Kismet Rest API taken from the python docs"""

    def __init__(self, host: str, api_key: str):
        #self.client = Devices(host_uri=host, api_key=api_key) # - Error: requires login
        self.host = host.rstrip("/")
        self.session = requests.Session()
        self.session.cookies.set("KISMET", api_key)

    def fetch_devices(self) -> list[dict]:
        #return list(self.client.all())
        # other api calls https://www.kismetwireless.net/docs/api/devices/
        response = self.session.get(f"{self.host}/devices/last-time/0/devices.json", timeout=10)
        response.raise_for_status() # check for error
        return response.json()

class JSONSource(DeviceSource):
    """Device source is json file with test data"""

    def __init__(self, path: Path):
        self.path = path

    def __str__(self) -> str:
        return type(self).__name__ + " at " + self.path.__str__()

    def fetch_devices(self) -> list[dict]:
        with self.path.open(encoding="utf-8") as file:
            return json.load(file)
