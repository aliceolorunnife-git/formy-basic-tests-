import time
from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.edge.options import Options
from selenium.webdriver.common.by import By

# Setup WebDriver
edge_options = Options()
service = Service(r"C:\Webdrivers\msedgedriver.exe")
driver = webdriver.Edge(service=service, options=edge_options)

try:
    driver.get("https://formy-project.herokuapp.com/switch-window")
    driver.maximize_window()

    # Store the current window handle
    original_window = driver.current_window_handle

    # Click the button to open a new tab/window
    driver.find_element(By.ID, "new-tab-button").click()

    # Wait for the new window or tab
    time.sleep(2)

    # Loop through all open windows and switch to the new one
    for window_handle in driver.window_handles:
        if window_handle != original_window:
            driver.switch_to.window(window_handle)
            break

    # Now driver is controlling the new window/tab
    print("Switched to new window with title:", driver.title)

    # Do any operations on the new window here
    time.sleep(3)

    # Optionally, switch back to original window
    driver.switch_to.window(original_window)
    print("Switched back to original window with title:", driver.title)
    time.sleep(2)

finally:
    driver.quit()
