import asyncio

async def check_device():
    print("Starting device diagnosis...")
    await asyncio.sleep(3)
    print("Device diagnosis completed!")


async def main():
    task = asyncio.create_task(check_device())
    print("Other operations can continue...")
    await task

asyncio.run(main())