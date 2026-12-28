import asyncio

async def connect_device(device):
    for attempt in range(1,4):
        try:
            print(f"{device} attempt {attempt}")
            if attempt < 3:
                raise ConnectionError("Connection failed!")
            print(f"{device} connected successfully!\n")
            return True
        except ConnectionError as error:
            print(f"{device} : {error}")
            if attempt < 3:
                print("Retrying in 2 seconds...")
                await asyncio.sleep(2)

    return False

async def main():
    status = await connect_device("Router-01")
    print(f"Connection status : {status}")


asyncio.run(main())
                