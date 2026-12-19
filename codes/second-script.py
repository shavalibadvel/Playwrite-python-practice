import re
from playwright.sync_api import sync_playwright, expect

with sync_playwright() as p:
    browser=p.chromium.launch(headless=False)
    context=browser.new_context()
    page=context.new_page()
    page.goto("https://practicesoftwaretesting.com/")







    parent=page.locator("body > app-root > div.container > app-overview > div:nth-child(3) > div.col-md-9 > div.container > a:nth-child(1)")
    parent.click()
    #parent.screenshot(path="product_screenshot.png")
    print(page.url)
    compare_button=page.locator("body > app-root > div.container > app-detail > div.row.my-3 > div:nth-child(2) > div.btn-group.mt-2 > button.btn.btn-outline-primary")
    compare_button.click()
    #compare_button.screenshot(path="compare_button_screenshot.png")
    context.close()
    browser.close()



















