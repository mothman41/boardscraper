from playwright.async_api import async_playwright
import asyncio

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)
        page = await browser.new_page()
        await page.goto("https://www.pinterest.com/LeonardoDaStinky/wallpapers/")
        await page.evaluate("window.scrollBy(0, 1000)")
        await asyncio.sleep(0.5)
        await page.evaluate("window.scrollBy(0, 1000)")
        await asyncio.sleep(2)



        
        
        pins = page.locator('div[class*="PinCard__imageWrapper"]')
        pins_amount = await pins.count()
        
        for i in range(pins_amount):
            current_pin = pins.nth(i)
            image = current_pin.locator("img")
            link = await image.get_attribute("src")
            print(link)
        
        print(f"Links retrieved: {pins_amount}")

        await browser.close()

asyncio.run(main())