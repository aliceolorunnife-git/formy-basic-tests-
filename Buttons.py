from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.edge.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import os

# Setup Edge driver (adjust path as needed)
edge_options = Options()
service = Service(r"C:\Webdrivers\msedgedriver.exe")
driver = webdriver.Edge(service=service, options=edge_options)

try:
    driver.maximize_window()
    driver.get("https://formy-project.herokuapp.com/buttons")
    
    wait = WebDriverWait(driver, 10)
    
    # Example 1: Click the "Primary" button
    btn_primary = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "button.btn.btn-primary")))
    btn_primary.click()
    print("Clicked Primary button")
    time.sleep(1)
    
    # Example 2: Click the "Success" button
    btn_success = driver.find_element(By.CSS_SELECTOR, "button.btn.btn-success")
    btn_success.click()
    print("Clicked Success button")
    time.sleep(1)
    
    # Example 3: Click "Info" button
    btn_info = driver.find_element(By.CSS_SELECTOR, "button.btn.btn-info")
    btn_info.click()
    print("Clicked Info button")
    time.sleep(1)
    
    # Example 4: Click the "Warning" button
    btn_warning = driver.find_element(By.CSS_SELECTOR, "button.btn.btn-warning")
    btn_warning.click()
    print("Clicked Warning button")
    time.sleep(1)

    # Example 5: Click the "Danger" button
    btn_warning = driver.find_element(By.CSS_SELECTOR, "button.btn.btn-danger")
    btn_warning.click()
    print("Clicked Warning button")
    time.sleep(1)
    
    # Example 5: Click the "Link" button using CSS selector
    btn_link = driver.find_element(By.CSS_SELECTOR, "button.btn-lg.btn-link")
    btn_link.click()
    print("Clicked Link button using CSS selector")

    
    # Take screenshot after clicks
    screenshot_path = "formy_buttons_clicked.png"
    driver.save_screenshot(screenshot_path)
    print(f"Screenshot saved to {screenshot_path}")
    
except Exception as e:
    print("Error during test:", e)
    
finally:
    time.sleep(2)
    driver.quit()
