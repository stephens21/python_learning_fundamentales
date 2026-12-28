import asyncio

async def diagnostic_device(device):
    print(f"{device} : Diagnostic started!")
    await asyncio.sleep(2)
    if device == "Server-01":
        raise ConnectionError("Connection lost")
    if device == "PLC-01":
        raise ValueError("Invalide device data!")
    if device == "Camera-01":
        raise TimeoutError("Diagnostic timeout")

    print(f"{device} : Diagnostic completed!")
    return f"{device}: NORMAL"
    
async def main():
    devices = ["Router-01", "Server-01", "PLC-01", "Switch-01", "Camera-01"]
    results = await asyncio.gather(*(diagnostic_device(device) for device in devices),
                                      return_exceptions=True)

    for result in results:
        if isinstance(result, ConnectionError):
            print(f"Server-01: CONNECTION ERROR")
        elif isinstance(result, ValueError):
            print(f"PLC-01: INVALID DATA")
        elif isinstance(result, TimeoutError):
            print(f"Camera-01: TIMEOUT")
        else:
            print(result)
    

asyncio.run(main())