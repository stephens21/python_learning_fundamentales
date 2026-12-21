import asyncio
from services.diagnostic import diagnose_device

devices = [
    {"name": "Router-01", "response_time": 2},
    {"name": "Server-01", "response_time": 4},
    {"name": "PLC-01", "response_time": 8}
]

async def safe_diagnose(device):
    try:
        result = await asyncio.wait_for(diagnose_device(device), timeout=5)
        return result
    except asyncio.TimeoutError:
        print(f"TIMEOUT: {device['name']} did not respond!")
        return {
            "name": device['name'],
            "status":"TIMEOUT"
        }

async def main():
    tasks = [asyncio.create_task(safe_diagnose(device)) for device in devices]
    results = await asyncio.gather(*tasks)
    print("\n=================================")
    print("FINAL DIAGNOSTIC REPORT")
    print("=================================")
    for result in results:
                print(f"Device : {result['name']}")
                print(f"Status : {result['status']}")
    print("=================================")
   

asyncio.run(main())
