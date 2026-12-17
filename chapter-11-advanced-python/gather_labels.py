import asyncio

async def label(code):
    await asyncio.sleep(0)
    return f"Box {code}"

async def main():
    labels = await asyncio.gather(
        label("A"), label("B")
    )
    print(labels)

asyncio.run(main())
