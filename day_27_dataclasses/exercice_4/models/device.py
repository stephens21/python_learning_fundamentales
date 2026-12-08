from dataclasses import dataclass
from .device_metrics import DeviceMetrics
from .device_identity import DeviceIdentity


@dataclass
class Device:
    identity: DeviceIdentity
    metrics: DeviceMetrics