import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.firefox.service import Service
from selenium.webdriver.firefox.options import Options

serv_obj = Service("C:\\Drivers\\geckodriver.exe")
options = Options()
options.binary_location = r'C:\Program Files\Mozilla Firefox\firefox.exe'
driver = webdriver.Firefox(service=serv_obj, options=options)
driver.maximize_window()

# get() to launch app url in browser
driver.get("https://demo.nopcommerce.com/register")
print(driver.title)
driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
print(driver.title)

print("------ On Browser Back Command ------ ")
driver.back()
time.sleep(2)
print(driver.title)

print("------ On Browser forward Command ------ ")
driver.forward()
time.sleep(2)
print(driver.title)

driver.refresh()
time.sleep(2)
OrangeHRMIncLink = driver.find_element(By.XPATH,"//a[contains(text(),'OrangeHRM')]")
OrangeHRMIncLink.click()
time.sleep(2)

# Close() --> closed single browser instance / window where driver focus is & not kill browser process
#driver.close()

# quit() --> quite kills browser process thus closes all browser instances / windows if opened
driver.quit()