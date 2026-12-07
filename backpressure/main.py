import asyncio

async def producer(queue):
    for i in range(1, 11):
        token = f"Token {i}"
        await queue.put(token)
        print(f"Produced: {token}")
        await asyncio.sleep(0.2)

    await queue.put(None)

async def consumer(queue):
    while True:
        token = await queue.get()

        if token is None:
            break

        print(f"Consumed: {token}")
        await asyncio.sleep(1)

async def main():
    queue = asyncio.Queue(maxsize=3)

    await asyncio.gather(
        producer(queue),
        consumer(queue)
    )

asyncio.run(main())