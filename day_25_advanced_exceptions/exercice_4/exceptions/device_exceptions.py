class DeviceError(Exception):
    pass

class DeviceConnectionError(DeviceError):
    pass

class InvalidDeviceDataError(DeviceError):
    pass