from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.edge.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import os

# Setup WebDriver
edge_options = Options()
service = Service(r"C:\Webdrivers\msedgedriver.exe")  # Adjust if needed
driver = webdriver.Edge(service=service, options=edge_options)

try:
    # Step 1: Open the Autocomplete form
    driver.get("https://formy-project.herokuapp.com/autocomplete")
    driver.maximize_window()

    # Step 2: Enter a partial address into the autocomplete field
    address_field = driver.find_element(By.ID, "autocomplete")
    address_field.send_keys("1600 Amphitheatre")  # Google HQ

    # Step 3: Wait for the dropdown suggestion to appear
    wait = WebDriverWait(driver, 10)
    wait.until(EC.presence_of_element_located((By.CLASS_NAME, "pac-item")))

    # Step 4: Press down and enter to select the first suggestion
    address_field.send_keys(Keys.ARROW_DOWN)
    address_field.send_keys(Keys.RETURN)

    # Step 5: Wait a moment for the address fields to fill
    time.sleep(2)

    # Optional: You can extract filled fields if needed:
    city = driver.find_element(By.ID, "locality").get_attribute("value")
    state = driver.find_element(By.ID, "administrative_area_level_1").get_attribute("value")
    zip_code = driver.find_element(By.ID, "postal_code").get_attribute("value")

    print(f"📍 Autocompleted Address: {city}, {state}, {zip_code}")

    # Step 6: Submit the form (button at the bottom)
    driver.find_element(By.CSS_SELECTOR, "input.btn.btn-lg.btn-primary").click()

    # Step 7: Take screenshot after submission
    screenshot_path = "autocomplete_submission.png"
    driver.save_screenshot(screenshot_path)
    print(f"📸 Screenshot saved to {screenshot_path}")

except Exception as e:
    print("❌ Test failed:", e)

finally:
    time.sleep(3)
    driver.quit()
