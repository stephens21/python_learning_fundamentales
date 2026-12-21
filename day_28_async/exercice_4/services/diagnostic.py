import asyncio

async def diagnostic_device(device):
    print(f"Starting diagnostic for {device['name']}...")
    await asyncio.sleep(2)
    print(f"{device['name']} end diagnostic...")
    return {
        "name": device['name'],
        "status": "NORMAL"
    }