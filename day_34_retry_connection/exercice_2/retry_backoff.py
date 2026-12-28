import asyncio

async def connect_device(device):
    max_attempts = 4
    for attempt in range(1,5):
        try:
            print(f"{device} attempt {attempt}")
            
            if attempt < max_attempts:
                raise ConnectionError("Connection failed!")
            print(f"{device} connected successfully!\n")
            return True
        except ConnectionError as error:
            print(f"{device} : {error}")
            if attempt < max_attempts:
                delay = 1 * (2 **(attempt - 1))
                print(f"Retrying in {delay} seconds...")
                await asyncio.sleep(delay)

    return False

async def main():
    status = await connect_device("Router-01")
    print(f"Connection status : {status}")


asyncio.run(main())
                