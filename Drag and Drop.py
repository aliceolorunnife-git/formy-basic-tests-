from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.edge.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver import ActionChains
import time
import os

# Setup Edge driver
edge_options = Options()
# You can add options if needed, e.g., headless etc.
service = Service(r"C:\Webdrivers\msedgedriver.exe")
driver = webdriver.Edge(service=service, options=edge_options)

try:
    driver.maximize_window()

    # Navigate to the drag & drop page
    driver.get("https://formy-project.herokuapp.com/dragdrop")
    time.sleep(1)  # small wait so the page loads

    # Locate the draggable and droppable elements
    # Inspect the page to get correct locators
    draggable = driver.find_element(By.ID, "image")  # the element to drag
    target = driver.find_element(By.ID, "box")        # the box to drop into

    # Perform drag and drop using ActionChains
    actions = ActionChains(driver)
    actions.drag_and_drop(draggable, target).perform()

    # Wait to see the result
    time.sleep(1)

    # Take a screenshot
    screenshot_path = "drag_and_drop_result.png"
    driver.save_screenshot(screenshot_path)
    print(f"Screenshot saved to {screenshot_path}")

    # You might want to check something changed, e.g., target has child or background changed etc.
    print("Drag and drop attempted")

except Exception as e:
    print("Error during drag-and-drop:", e)

finally:
    time.sleep(2)
    driver.quit()
