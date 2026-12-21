import asyncio

async def diagnose_device(name):
    print(f"Starting diagnostic : {name}")
    await asyncio.sleep(2)
    print(f"{name} diagnostic completed!")

async def main():
    async with asyncio.TaskGroup() as group:
        group.create_task(diagnose_device("Router-01"))
        group.create_task(diagnose_device("Server-01"))
        group.create_task(diagnose_device("PLC-01"))

asyncio.run(main())