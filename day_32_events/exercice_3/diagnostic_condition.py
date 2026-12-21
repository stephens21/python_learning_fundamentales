import asyncio
condition = asyncio.Condition()
device_available = False

async def diagnostic_worker(worker_id):
    global device_available
    print(
        f"Worker-{worker_id}:Waiting for device..."
    )
    async with condition:
        await condition.wait_for(lambda:device_available)
    print(f"Worker-{worker_id}: Device available. Starting diagnostic!")
    await asyncio.sleep(2)
    print(f"Worker-{worker_id}: Diagnostic completed!")

async def supervisor():
    global device_available
    await asyncio.sleep(5)

    async with condition:
        device_available = True
        print(f"Supervisor:Device is now available!")
        condition.notify_all()

async def main():
    workers = [asyncio.create_task(diagnostic_worker(i)) for i in range(1,4)]
    superviser = asyncio.create_task(supervisor())

    await asyncio.gather(*workers, superviser)

asyncio.run(main())
