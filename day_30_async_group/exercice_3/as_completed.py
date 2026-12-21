import asyncio

async def diagnose_device(device):
    print(f"Starting diagnosis : {device['name']}")
    await asyncio.sleep(device['response_time'])
    print(f"{device['name']} diagnosis completed!")
    return {"name": device['name'], "status": "NORMAL"}

async def main():
    devices = [
        {"name": "Router-01", "response_time": 2},
        {"name": "Server-01", "response_time": 4},
        {"name": "PLC-01", "response_time": 3}
    ]

    tasks = [asyncio.create_task(diagnose_device(device)) for device in devices]

    for completed_task in asyncio.as_completed(tasks):
        result = await completed_task
        print(f"{result['name']} : {result['status']}")

asyncio.run(main())
