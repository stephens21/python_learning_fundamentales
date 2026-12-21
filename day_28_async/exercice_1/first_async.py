import asyncio

async def check_device():
    print("Starting device diagnosis...")
    await asyncio.sleep(2)
    print("Device diagnosis completed!")


asyncio.run(check_device())