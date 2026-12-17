from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    # Launch the browser (chromium, firefox, or webkit)
    browser = p.chromium.launch(headless=False)  # Set headless=False to see the browser
    page = browser.new_page()
    page.goto("https://playwright.dev/")
    print(page.title())  # Prints the page title
    page.screenshot(path="example.png")  # Takes a screenshot
    browser.close()