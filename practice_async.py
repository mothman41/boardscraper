import asyncio
import time

async def table1(): 
    print("Takes table 1's order (pizza)")
    await asyncio.sleep(2)
    print("chef has cooked pizza")

async def table2():
    print("Takes table 1's order (pie)")
    await asyncio.sleep(2)
    print("chef has cooked pie") 

async def main():
    start = time.time()

    await asyncio.gather(
        table1(),
        table2()
    )

    print(f"Time elapsed = {time.time()-start}")
asyncio.run(main())