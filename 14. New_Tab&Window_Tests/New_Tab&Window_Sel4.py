import time

from selenium import webdriver
from selenium.webdriver import Keys
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

serv_obj = Service("C:\\Drivers\\chromedriver-win64\\chromedriver.exe")
driver = webdriver.Chrome(service=serv_obj)
driver.implicitly_wait(10)
driver.maximize_window()
driver.get("https://demo.nopcommerce.com/")

# switching to new tab # selenium 4 code
driver.switch_to.new_window('tab')
driver.get("https://testautomationpractice.blogspot.com/")

# switching to new window # selenium 4 code
driver.switch_to.new_window('window')
driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
OrangeHRMLink = driver.find_element(By.LINK_TEXT,"OrangeHRM, Inc")
LinkClick = Keys.CONTROL+Keys.RETURN
OrangeHRMLink.send_keys(LinkClick)
time.sleep(2)

windows = driver.window_handles
print(len(windows))

i = len(windows) -1
while i != -1 :
    driver.switch_to.window(windows[i])
    time.sleep(1)
    print(driver.title)
    i-=1
    driver.close()

print('Reached Out of while loop')
