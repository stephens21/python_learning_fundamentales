from dataclasses import dataclass

@dataclass(frozen=True)
class DeviceIdentity:
    serial_number:str
    name:str
    manufacturer:str
    device_type:str