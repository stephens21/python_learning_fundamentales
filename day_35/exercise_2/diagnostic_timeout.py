import asyncio

async def diagnostic_device(device, duration):
    
    print(f"Starting {device} diagnostic")
    await asyncio.sleep(duration)
    print(f"Completed {device} diagnostic")
    return {
        "device": device,
        "status": "SUCCESS"
    }

async def safe_diagnostic(device, duration):
        try:
           
            result = await asyncio.wait_for(diagnostic_device(device, duration), timeout=3)
            return result
          
        
        except asyncio.TimeoutError:
            print(f"{device}:Diagnostic timeout!")
            return {
                    "device": device,
                    "status": "TIMEOUT"
                }

async def main():
    devices = [
    ("Router-01", 2),
    ("Server-01", 5),
    ("PLC-01", 1),
    ("Switch-01", 4)
    ]
    results = await asyncio.gather(
         *(safe_diagnostic(device, duration)
           for device, duration in devices)
    )
    print("\n========== DIAGNOSTIC REPORT ==========")
    for result in results:
         print(f"{result['device']} : {result['status']}")


asyncio.run(main())


