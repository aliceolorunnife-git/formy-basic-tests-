import time
from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.edge.options import Options
from selenium.webdriver.common.by import By

# Setup WebDriver
edge_options = Options()
service = Service(r"C:\Webdrivers\msedgedriver.exe")  # Make sure this path is correct
driver = webdriver.Edge(service=service, options=edge_options)

try:
    # Navigate to the form page
    driver.get("https://formy-project.herokuapp.com/scroll")
    driver.maximize_window()

    # Scroll down to the form
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
    time.sleep(2)  # Wait for the page to load

    # Fill out the form
    driver.find_element(By.ID, "name").send_keys("John Doe")
    driver.find_element(By.ID, "date").send_keys("01/01/1990")

    # No form submission click here

    # Wait for a moment to observe the filled form
    time.sleep(3)

finally:
    # Close the browser
    driver.quit()
