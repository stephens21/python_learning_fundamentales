import asyncio

async def diagnostic_device(device, semaphore):
    async with semaphore:
        print(f"Starting {device} diagnostic")
        await asyncio.sleep(2)
        print(f"Completed {device} diagnostic")


async def main():
    devices = [
    "Router-01",
    "Router-02",
    "Server-01",
    "PLC-01",
    "Switch-01"
    ]
    semaphore = asyncio.Semaphore(2)
    await asyncio.gather(*(diagnostic_device(device, semaphore) for device in devices))

asyncio.run(main())