import asyncio


async def diagnostic_device(device):
    try:
        print(f"{device['name']} : Diagnostic started!")
        await asyncio.sleep(device['delay'])
        if device['name'] == "PLC-01":
            raise ConnectionError("PLC unavailable!")
    
        print(f"{device['name']} : Diagnostic completed!")
       
    except asyncio.CancelledError:
        print(f"{device['name']}: Diagnostic cancelled!")
        raise

    
async def make_device_availabe(device):
    await asyncio.sleep(device['delay'])
    await diagnostic_device(device['name'])

async def main():
    devices = [
        {"name": "Router-01", "delay": 5},
          {"name": "Server-01", "delay": 5},
            {"name": "PLC-01", "delay": 2},
              {"name": "Switch-01", "delay": 5}
              ]
    try:
        async with asyncio.TaskGroup() as group:
            for device in devices:
                group.create_task(diagnostic_device(device))

    except* ConnectionError as errors:
        for error in errors.exceptions:
            print(f"Diagnostic error: {error}")
   
   
    

asyncio.run(main())