import asyncio

async def check_router():
        
        print("Starting Router diagnosis...")
        await asyncio.sleep(2)
        print("Router diagnosis completed!")
        print("\n")

async def check_server():
        print("Starting Server diagnosis...")
        await asyncio.sleep(2)
        print("Server diagnosis completed!")
        print("\n")

async def check_plc():
         print("Starting PLC diagnosis...")
         await asyncio.sleep(2)
         print("PLC diagnosis completed!")
         print("\n")

async def main():
        await check_router()
        await check_server()
        await check_plc()

asyncio.run(main())