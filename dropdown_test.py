from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
import time

driver = webdriver.Chrome()

driver.get("https://www.saucedemo.com")

driver.find_element(By.ID,"user-name").send_keys("standard_user")
driver.find_element(By.ID,"password").send_keys("secret_sauce")

driver.find_element(By.ID,"login-button").click()

dropdown = Select(driver.find_element(By.CLASS_NAME,"product_sort_container"))

dropdown.select_by_visible_text("Price (low to high)")

time.sleep(3)

print("Dropdown Selected")

driver.quit()