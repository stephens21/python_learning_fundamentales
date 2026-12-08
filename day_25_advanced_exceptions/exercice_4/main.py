from services import device_validator as validator
from exceptions import device_exceptions as e


devices = [
    ("Router-01", 45, 50, "192.168.1.1"),
    ("Server-01", 95, 92, "192.168.1.2"),
    ("PLC-01", 75, "invalid", "192.168.1.3"),
    ("Switch-01", 60, 80, ""),
    ("Camera-01", 110, 45, "192.168.1.5"),
    ("Sensor-01", 50, 65, "192.168.1.6")
]

for device in devices:
    try:
        result = validator.validate_device_data(*device)
        print(result)

    except e.DeviceConnectionError as error:
        print(f"Connection error on {device[0]}: {error}")

    except e.InvalidDeviceDataError as error:
        print(f"Data error on {device[0]}: {error}")

    except (ValueError, TypeError) as error:
        print(f"Error on {device[0]}: {error}")