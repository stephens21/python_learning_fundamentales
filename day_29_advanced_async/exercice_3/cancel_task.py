import asyncio

async def diagnose_device():
    try:
        print("Diagnosis started...")
        await asyncio.sleep(10)
        print("Diagnosis completed!")
    except asyncio.CancelledError:
        print("Diagnosis cancelled!")
        raise

async def main():
    task = asyncio.create_task(diagnose_device())
    await asyncio.sleep(2)
    task.cancel()

    try:
        await task
    except asyncio.CancelledError:
        print("Task successfully cancelled!")
    
        
asyncio.run(main())

