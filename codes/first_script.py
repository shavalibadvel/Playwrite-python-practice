import re
from playwright.sync_api import sync_playwright, expect

with sync_playwright() as p:
    browser=p.chromium.launch(headless=False)
    context=browser.new_context()
    page=context.new_page()
    page.goto("https://practicesoftwaretesting.com/")

    element=page.get_by_role("link",name=re.compile("home",re.IGNORECASE))
    element.click()
    print(element.text_content())
    signElement=page.locator('//*[@id="navbarSupportedContent"]/ul/li[4]/a')
    text=signElement.text_content()
    print(signElement.text_content())
    signElement.click()
    page.screenshot(path=text+"_screenshot.png")
    expect(page).to_have_url("https://practicesoftwaretesting.com/sign-in/")
    context.close()
    browser.close()