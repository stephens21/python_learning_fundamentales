import asyncio

async def main():
    queue = asyncio.Queue()

    devices = [
        "Router-01",
        "Server-01",
        "PLC-01",
        "Camera-01",
        "Gateway-01"
    ]
    for device in devices:
        await queue.put(device)
    

   
    print(f"Devices waiting: {queue.qsize()}")
    counter = 1

    while not queue.empty():
         device = await queue.get()
         print(f"Processing {counter} : {device}")
         queue.task_done()
         counter += 1

    
    await queue.join()

    print("All diagnostic requests processed!")


asyncio.run(main())

