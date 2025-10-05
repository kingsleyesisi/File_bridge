from playwright.sync_api import sync_playwright, expect

def run(playwright):
    browser = playwright.chromium.launch(headless=True)
    context = browser.new_context()
    page = context.new_page()

    try:
        # Navigate to the receiver page
        page.goto("http://127.0.0.1:8000/receiver")

        # Fill in the form to join a room
        page.get_by_label("Display Name").fill("Jules")
        page.get_by_label("Room Name").fill("Test-Room")
        page.get_by_role("button", name="Connect to Room").click()

        # Wait for the chat page to load and verify title
        expect(page).to_have_title("Room: Test-Room - FileBridge")

        # Take a screenshot of the desktop view
        page.screenshot(path="jules-scratch/verification/desktop_chat_view.png")

        # Change viewport to a mobile size
        page.set_viewport_size({"width": 375, "height": 667})

        # Take a screenshot of the initial mobile view
        page.screenshot(path="jules-scratch/verification/mobile_chat_view_initial.png")

        # Send a long message to verify text wrapping
        long_message = "This is a very long message designed to test the text wrapping functionality of the chat interface. It should wrap to multiple lines without breaking the layout of the message bubble."
        page.get_by_placeholder("Type your message or drag files here...").fill(long_message)
        page.get_by_role("button", name="Send Message").click()

        # Wait for the message to appear, using the first match
        expect(page.get_by_text(long_message).first).to_be_visible()

        # Take a screenshot of the message
        page.screenshot(path="jules-scratch/verification/long_message_wrap_test.png")

    except Exception as e:
        print(f"An error occurred: {e}")
        # Take a screenshot on error for debugging
        page.screenshot(path="jules-scratch/verification/error_screenshot.png")
    finally:
        browser.close()

with sync_playwright() as playwright:
    run(playwright)