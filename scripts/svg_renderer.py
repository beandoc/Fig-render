import asyncio
from playwright.async_api import async_playwright
import os

class Renderer:
    @staticmethod
    async def svg_to_png(svg_code: str, output_path: str):
        async with async_playwright() as p:
            browser = await p.chromium.launch()
            page = await browser.new_page()
            
            # Create a simple HTML wrapper
            html_content = f"""
            <html>
            <body style="margin: 0; display: flex; justify-content: center; align-items: center; background: white;">
                {svg_code}
            </body>
            </html>
            """
            
            await page.set_content(html_content)
            
            # Wait for content to load
            await page.wait_for_timeout(1000)
            
            # Take screenshot of the SVG element
            svg_element = await page.query_selector("svg")
            if svg_element:
                await svg_element.screenshot(path=output_path)
            else:
                await page.screenshot(path=output_path)
                
            await browser.close()

def render_svg(svg_code: str, output_path: str):
    asyncio.run(Renderer.svg_to_png(svg_code, output_path))
