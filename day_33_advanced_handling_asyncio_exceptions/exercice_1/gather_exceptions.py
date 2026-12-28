import asyncio


async def diagnostic_device(device):
    await asyncio.sleep(2)
    if device == "PLC-01":
        raise ConnectionError("PLC unavailable!")

    print(f"{device} : Diagnostic completed!")
    return {
        'name': device,
        'statut': "NORMAL"
    }

async def main():
    devices = ["Router-01", "Server-01", "PLC-01", "Switch-01"]
    results = await asyncio.gather(*(diagnostic_device(device) for device in devices),
                                      return_exceptions=True)

    for result in results:
        if isinstance(result, Exception):
            print(f"Diagnostic failed:{result}")
        else:
            print(result)
    

asyncio.run(main())