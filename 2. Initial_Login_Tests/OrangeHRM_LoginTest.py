import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.firefox.service import Service
from selenium.webdriver.firefox.options import Options

# Webdriver Object creation
serv_obj = Service("C:\\Drivers\\geckodriver.exe")
options = Options()
options.binary_location = r'C:\Program Files\Mozilla Firefox\firefox.exe'
driver = webdriver.Firefox(service=serv_obj, options=options)
driver.maximize_window()

# Launching AUT
driver.get('https://opensource-demo.orangehrmlive.com/web/index.php/auth/login')
time.sleep(2)

# Locate web elements on Login Page
driver.find_element("name", "username").send_keys("Admin")
driver.find_element("name", "password").send_keys("admin123")
driver.find_element("xpath", "//button[@type='submit']").click()

# Capture actual title of Dashboard page on successful login
actual_title = driver.title
expected_title = 'OrangeHRM'

# Assertion
if actual_title == expected_title:
    print("OrangeHRM Login Test Passed")
else:
    print("OrangeHRM Login Test Failed")

# close the driver instance
driver.close()