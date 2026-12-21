import asyncio
from services.diagnostic import diagnostic_device

devices = [
    {"name": "Router-01", "type": "Router", "ip": "192.168.1.1"},
    {"name": "Server-01", "type": "Server", "ip": "192.168.1.2"},
    {"name": "PLC-01", "type": "PLC", "ip": "192.168.1.3"}
]

async def main():
    try:
        results = await asyncio.gather(
    *(diagnostic_device(device) for device in devices)
)
       
        print("=======================================")
        print("FINAL DIAGNOSTIC REPORT")
        print("=======================================")
        for result in results:
            print(f"{result['name']}: {result['status']}")
        print("=======================================")
    except ValueError as error:
        print(f"Data error {error}")

asyncio.run(main())
        
        
        
            
        




