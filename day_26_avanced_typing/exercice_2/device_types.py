from typing import Union, Optional

def validate_cpu(cpu_usage: Union[int, float]) -> bool:
    if isinstance(cpu_usage, bool) or not isinstance(cpu_usage, (int, float)):
        raise TypeError("CPU must be numeric")
        
    
    if cpu_usage < 0 or cpu_usage > 100:
        raise ValueError("CPU must be between 0 and 100")
    
    return True

def get_device_ip(device_name: str) -> Optional[str]:

    if device_name == "Router-01":
        return "192.168.1.1"

    if device_name == "Server-01":
        return "192.168.1.2"

    return None

test_cpu_list = [75, 75.5, "invalid", True, 110]
devices = ["Router-01", "Server-01", "PLC-01"]



for cpu in test_cpu_list:
    try:
        result = validate_cpu(cpu)
        print(result)
    except (ValueError, TypeError) as error:
        print(f"Data error: {error}")

for device in devices:
    try:
        result = get_device_ip(device)
        print(result)
    except (ValueError, TypeError) as error:
        print(f"Data error: {error}")
