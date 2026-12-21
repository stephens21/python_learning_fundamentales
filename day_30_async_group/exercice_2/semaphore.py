import asyncio

semaphore = asyncio.Semaphore(2)

async def diagnose_device(name):
    async with semaphore:
        print(f"Starting diagnosis:{name}")
        await asyncio.sleep(3)
        print(f"Diagnosis compleleted:{name}")

async def main():
    devices = ["Router-01", "Server-01", "PLC-01", "Camera-01", "Gateway-01"]
    await asyncio.gather(*(diagnose_device(device) for device in devices))

asyncio.run(main())