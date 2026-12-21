import asyncio

async def diagnose_device(device):
    print(f"Diagnosis for {device['name']} started...")
    await asyncio.sleep(device["response_time"])
    print(f"{device['name']} diagnosis ended...")
    return {
        "name": device["name"],
        "status": "NORMAL"
    }