from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.edge.options import Options
from selenium.webdriver.common.by import By
import time

# Setup Edge WebDriver
edge_options = Options()
service = Service(r"C:\Webdrivers\msedgedriver.exe")
driver = webdriver.Edge(service=service, options=edge_options)

try:
    # Open the Buttons page
    driver.get("https://formy-project.herokuapp.com/buttons")
    driver.maximize_window()
    time.sleep(1)

    # Step 1: Click the Dropdown button
    dropdown_button = driver.find_element(By.CSS_SELECTOR, "button.dropdown-toggle")
    dropdown_button.click()
    print("Clicked dropdown toggle button")
    time.sleep(1)

    # Step 3: Click the "Dropdown link 1" using full XPath
    dropdown_link_1 = driver.find_element(By.XPATH, '/html/body/div/form/div[3]/div/div/div/div/div/a[1]')
    dropdown_link_1.click()
    print("✅ Clicked 'Dropdown link 1' using absolute XPath")

    # Optional: Screenshot
    time.sleep(1)
    driver.save_screenshot("dropdown_clicked.png")

except Exception as e:
    print("Error during dropdown test:", e)

finally:
    time.sleep(2)
    driver.quit()
