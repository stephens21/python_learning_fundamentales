import asyncio

async def producer(queue):
    devices = [
            "Router-01",
            "Server-01",
            "PLC-01",
            "Camera-01",
            "Gateway-01"
        ]
    for device in devices:
        await queue.put(device)
        print(f"PRODUCER : {device} added to queue")

    await queue.put(None)

async def consumer(queue):
    while True:
        device = await queue.get()
        if device is None:
            queue.task_done()
            print("Consumer stopped!")
            break
        
        print(f"CONSUMER : Processing {device}")
        await asyncio.sleep(2)
        print(f"CONSUMER : Completed {device}")
        queue.task_done()

    



async def main():
    queue = asyncio.Queue()
    producer_task = asyncio.create_task(producer(queue))
    consumer_task = asyncio.create_task(consumer(queue))
    await producer_task
    await queue.join()
    await consumer_task
    print("All diagnostic requests processed!")
   
   
   
    
asyncio.run(main())
