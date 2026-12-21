import asyncio
import time

async def check_router():
        
        print("Starting Router diagnosis...")
        await asyncio.sleep(2)
        print("Router diagnosis completed!")
       

async def check_server():
        print("Starting Server diagnosis...")
        await asyncio.sleep(2)
        print("Server diagnosis completed!")
       

async def check_plc():
         print("Starting PLC diagnosis...")
         await asyncio.sleep(2)
         print("PLC diagnosis completed!")
        

async def main():
        start = time.perf_counter()
        await asyncio.gather(
            check_router(),
            check_server(),
            check_plc()
        )
        end = time.perf_counter()
        print(f"Total execution time: {end - start:.2f} seconds")

asyncio.run(main())