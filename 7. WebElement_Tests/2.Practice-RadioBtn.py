import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.implicitly_wait(10)
driver.maximize_window()

gender = 'male'

driver.get("https://testautomationpractice.blogspot.com/")

radioBtn = driver.find_element(By.XPATH,"//input[@type='radio' and @id='"+gender+"']")
if radioBtn.is_enabled() and not radioBtn.is_selected():
    radioBtn.click()

print(gender+" radioBtn got selected True or false?", radioBtn.is_selected())
time.sleep(3)

driver.quit()