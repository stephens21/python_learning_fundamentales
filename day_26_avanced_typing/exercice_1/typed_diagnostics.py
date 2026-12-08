def diagnostic_cpu(cpu_usage: float) -> str:
    if isinstance(cpu_usage, bool) or not isinstance(cpu_usage, (int, float)):
        raise TypeError("CPU must be numeric")

    if cpu_usage < 0 or cpu_usage > 100:
        raise ValueError("CPU must be between 0 and 100")
    if cpu_usage >= 90:
        return "CRITICAL"
    elif cpu_usage >= 70:
        return "WARNING"
    return "NORMAL"


def diagnostic_memory(memory_usage: float) -> str:

    if isinstance(memory_usage, bool) or not isinstance(memory_usage, (int, float)):
        raise TypeError("Memory must be numeric")

    if memory_usage < 0 or memory_usage > 100:
        raise ValueError("Memory must be between 0 and 100")

    
    if memory_usage >= 90:
        return "CRITICAL"
    elif memory_usage >= 75:
        return "WARNING"
    return "NORMAL"

def validate_device_name(device_name : str) -> bool:
    if not isinstance(device_name, str):
        raise TypeError("Device name must be a string")

    if not device_name.strip():
        raise ValueError("Device name cannot be empty")

    return True

def run(device_name:str, cpu_usage:float, memory_usage:float) -> dict:
    validate_device_name(device_name)
    return {
        "device_name": device_name,
        "cpu_usage": diagnostic_cpu(cpu_usage=cpu_usage),
        "memory_usage": diagnostic_memory(memory_usage=memory_usage)
    }

devices = [
    ("Router-01", 45, 50),
    ("Server-01", 95, 92),
    ("PLC-01", 75, "invalid"),
    ("", 60, 80,),

]

for device in devices:
    try:
        result = run(*device)
        print(result)
    except (ValueError, TypeError) as error:
        print(f"Data error: {error}")