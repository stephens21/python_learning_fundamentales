class DeviceError(Exception):
    pass

class DeviceConnectionError(DeviceError):
    pass

class InvalidDeviceDataError(DeviceError):
    pass

def connect_device(ip_address):

    if not ip_address:
        raise DeviceConnectionError(f"Device failed to connect")

    return f"Device connected successfully"

tests = ["192.168.1.1", ""]

for item in tests:
    try:
        result = connect_device(item)
        print(f"{result}")

    except DeviceConnectionError as error:
        print(f"Connection error : {error}")
    