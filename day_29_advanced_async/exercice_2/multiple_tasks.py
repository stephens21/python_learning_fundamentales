import asyncio

async def check_router():
        
        print("Starting Router diagnosis...")
        await asyncio.sleep(3)
        print("Router diagnosis completed!")
        return f"Router-01: NORMAL"

async def check_server():
        print("Starting Server diagnosis...")
        await asyncio.sleep(3)
        print("Server diagnosis completed!")
        return f"Server-O1 :  NORMAL"

async def check_plc():
         print("Starting PLC diagnosis...")
         await asyncio.sleep(3)
         print("PLC diagnosis completed!")
         return f"PLC-O1: NORMAL"

async def main():
        task_router = asyncio.create_task(check_router())
        task_server = asyncio.create_task(check_server())
        task_plc = asyncio.create_task(check_plc())

        results = await asyncio.gather(task_router, task_server, task_plc)

        for result in results:
                print(result)

asyncio.run(main())