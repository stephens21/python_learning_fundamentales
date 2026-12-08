from dataclasses import dataclass

@dataclass(frozen=True)
class DeviceIdentity:
    serial_number:str
    name:str
    manufacturer:str
    device_type:str


router = DeviceIdentity(name="Router-01", serial_number="SN-001", manufacturer="Cisco", device_type="Router")
plc = DeviceIdentity(name="PLC-01", serial_number="SN-002", manufacturer="Siemens", device_type="PLC")

print(f"{router}\n")
print(f"{plc}\n")

router.name = "Router-02"

print(f"{router}")

