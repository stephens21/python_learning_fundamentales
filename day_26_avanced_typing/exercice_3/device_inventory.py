
def get_devices() -> list[dict[str, object]]:
    return[
    {
        "name": "Router-01",
        "ip_address": "192.168.1.1",
        "cpu_usage": 45.5,
        "memory_usage": 50.0,
        "is_connected": True
    },
    {
        "name": "Server-01",
        "ip_address": "192.168.1.2",
        "cpu_usage": 95.0,
        "memory_usage": 92.0,
        "is_connected": True
    },
    {
        "name": "PLC-01",
        "ip_address": None,
        "cpu_usage": 75.0,
        "memory_usage": 80.0,
        "is_connected": False
    }
]

def display_devices(
    devices: list[dict[str, object]]
) -> None:
    for device in devices:
        ip_address = device["ip_address"]

        if ip_address is None:
            ip_address = "IP non disponible"

        print(f"Device : {device['name']}")
        print(f"IP : {ip_address}")
        print(f"CPU: {device['cpu_usage']}%")
        print(f"Memory : {device['memory_usage']}%")
        print(f"Connected : {device['is_connected']}")


if __name__ == "__main__":
    devices = get_devices()
    display_devices(devices=devices)