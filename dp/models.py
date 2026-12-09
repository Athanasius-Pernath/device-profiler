from dataclasses import dataclass

@dataclass
class DeviceTrail:
    mac: str
    manufacturer: str | None
    device_type: str | None
    total_packets: int 
    data_packets: int
    total_bytes: int
    timestamp: float

    @classmethod
    def from_kismet(cls, data: dict, timestamp: float) -> "DeviceTrail": # need to use forward reference when using v3.12 otherwis NameError when uninitialized 
        # add trail-id to correlate in logs etc?
        # TODO how to account for missing fields in the data
        return cls(
            mac=data["kismet.device.base.macaddr"],
            manufacturer=data.get("kismet.device.base.manuf", "Unknown"),
            device_type=data.get("kismet.device.base.type", "Unknown"),
            total_packets=data["kismet.device.base.packets.total"],
            data_packets=data["kismet.device.base.packets.data"],
            total_bytes=data["kismet.device.base.datasize"],
            timestamp=timestamp
        )

@dataclass
class DeviceFingerprint:
    device_id: str
    packet_count: int
    features: dict[str, float] # could make enum for feature value to allow comparison methods other than arithmetic
