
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
    value = float(value)

    if value < 0 or value > 100:
        raise ValueError(
            f"{resource_name} must be between 0 and 100"
        )

    return value


def monitor_device(device_name, cpu_usage, memory_usage):
    cpu_usage = validate_value(cpu_usage, "CPU")
    memory_usage = validate_value(memory_usage, "Memory")

    return {
        "device_name": device_name,
        "cpu_status": diagnostic_cpu(cpu_usage),
        "memory_status": diagnostic_memory(memory_usage)
    }


devices = [
    ("Router-01", 45, 50),
    ("Server-01", 95, 92),
    ("PLC-01", 75, "invalid"),
    ("Switch-01", 60, 80)
]

for device in devices:
    try:
        result = monitor_device(*device)
        print(result)

    except (ValueError, TypeError) as error:
        print(f"Data error on {device[0]}: {error}")
