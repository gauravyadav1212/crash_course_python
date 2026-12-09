import asyncio

# This is also called as co-routine (Meaning, it can hand over control to the caller before it is fully executed)
async def fetch_data(id, delay):
    print(f"Task {id}: started")
    await asyncio.sleep(delay)  # Pauses here and hands control back to asyncio
    print(f"Task {id}: finished")

async def main():
    # asyncio runs both coroutines concurrently on one thread
    await asyncio.gather(
        fetch_data(1, 2),
        fetch_data(2, 1)
    )

asyncio.run(main())  # Starts the asyncio event loop
