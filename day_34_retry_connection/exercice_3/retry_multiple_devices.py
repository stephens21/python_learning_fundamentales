import asyncio

async def connect_device(device, success_attempt):
    max_attempts = 4
    for attempt in range(1,max_attempts+1):
        try:
            print(f"{device} attempt {attempt}")
            
            if attempt < success_attempt:
                raise ConnectionError("Connection failed!")
            print(f"{device} connected successfully!\n")
            return { 'device': device, 'status': True}
        except ConnectionError as error:
            print(f"{device} : {error}")
            if attempt < max_attempts:
                delay = 1 * (2 **(attempt - 1))
                print(f"Retrying in {delay} seconds...")
                await asyncio.sleep(delay)

    return { 'device': device, 'status': False}

async def main():
    devices = [
        ('Router-01',3), ('Server-01', 2), ('PLC-01', 4), ('Switch-01', 1)
    ]
    results = await asyncio.gather(*(connect_device(device[0], device[1]) for device in devices))
    for result in results:
        print(f"{result['device']} Connection status : {result['status']}")


asyncio.run(main())
                