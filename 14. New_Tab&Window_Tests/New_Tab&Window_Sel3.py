import time

from selenium import webdriver
from selenium.webdriver import Keys
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

serv_obj = Service("C:\\Drivers\\chromedriver-win64\\chromedriver.exe")
ops = webdriver.ChromeOptions()
# ops.add_argument("--headless")
# driver = webdriver.Chrome(service=serv_obj, options=ops)
driver = webdriver.Chrome(service=serv_obj)
driver.implicitly_wait(10)
driver.maximize_window()

# Cntrl + Enter (Return) to open link in new tab # Selenium 3 code
driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
OrangeHRMLink = driver.find_element(By.LINK_TEXT,"OrangeHRM, Inc")
LinkClick = Keys.CONTROL+Keys.RETURN
OrangeHRMLink.send_keys(LinkClick)
tabs = driver.window_handles
driver.switch_to.window(tabs[1])
print(driver.title)
driver.switch_to.window(tabs[0])
time.sleep(2)
print(driver.title)
driver.quit()
