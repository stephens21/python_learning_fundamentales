from exceptions import device_exceptions as e

def connect_device(ip_address):

    if not ip_address:
        raise e.DeviceConnectionError(f"Device failed to connect")

    return f"Device connected successfully"


def diagnostic_cpu(cpu_usage):
    if cpu_usage >= 90:
        return "CRITICAL"
    elif cpu_usage >= 70:
        return "WARNING"
    return "NORMAL"


def diagnostic_memory(memory_usage):
    if memory_usage >= 90:
        return "CRITICAL"
    elif memory_usage >= 75:
        return "WARNING"
    return "NORMAL"


def validate_value(value, resource_name):
    try:
        value = float(value)

    except (ValueError, TypeError) as error:
        raise e.InvalidDeviceDataError(
            f"{resource_name} must be numeric"
        ) from error

    if value < 0 or value > 100:
        raise e.InvalidDeviceDataError(
            f"{resource_name} must be between 0 and 100"
        )

    return value


def validate_device_data(device_name, cpu_usage, memory_usage, ip_address):
    connection_status = connect_device(ip_address=ip_address)
    cpu_usage = validate_value(cpu_usage, "CPU")
    memory_usage = validate_value(memory_usage, "Memory")

    return {
        "device_name": device_name,
        "cpu_status": diagnostic_cpu(cpu_usage),
        "memory_status": diagnostic_memory(memory_usage),
        "ip_address": ip_address,
        "connection_status": connection_status
    }
