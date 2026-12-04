
devices = [
    {
        "name": "Router1",
        "device_type": "Router",
        "ip_address": "192.168.1.1"
    },
    {
        "name": "Server1",
        "device_type": "Server",
        "ip_address": "192.168.1.2"
    },
    {
        "name": "Router2",
        "device_type": "Router",
        "ip_address": "192.168.1.3"
    }

]

for device in devices:
    print(f"Device Name: {device['name']}, Type: {device['device_type']}, IP Address: {device['ip_address']}")