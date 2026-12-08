from typing import Optional, Union
from models import device

def validate_string(device_name:str) -> bool:
     
    if not isinstance(device_name, str):
        raise TypeError("Field must be a string")

    if not device_name.strip():
        raise ValueError("Field cannot be empty")

    return True

def validate_ip(ip_address:Optional[str]) -> bool:
    if ip_address is None:
        return True
            
    
    if not isinstance(ip_address, str):
        raise TypeError("IP must be a string")
    
    
    return True
        
def validate_resource(value: Union[int, float], resource_name:str) -> bool:

    validate_string(resource_name)

    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{resource_name} must be numeric")
        
    
    if value < 0 or value > 100:
        raise ValueError(f"{resource_name} must be between 0 and 100")
    
    return True

def validate_connection(status:bool) -> bool:
    if not isinstance(status, bool):
        raise TypeError("status must only be True/False")
    return True

def validate_device(device:device.Device) -> bool:

    if not validate_string(device_name=device.name) or not validate_ip(ip_address=device.ip_address) or not validate_resource(value=device.cpu_usage, resource_name="CPU") or not validate_resource(value=device.memory_usage, resource_name="RAM") or not validate_connection(status=device.is_connected):
        return False

    return True