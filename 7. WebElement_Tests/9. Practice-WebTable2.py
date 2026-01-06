import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver import ActionChains

Ops = webdriver.ChromeOptions()
Ops = Ops.add_argument("--disabled-notification")
srv_obj = Service("C:\\Drivers\\chromedriver-win64\\chromedriver.exe")
driver = webdriver.Chrome(service=srv_obj, options=Ops)

driver.get("https://testautomationpractice.blogspot.com/")
driver.implicitly_wait(10)
driver.maximize_window()

DynamicTable = driver.find_element(By.XPATH, "//h2[starts-with(text(),'Dynamic')]")
driver.execute_script("arguments[0].scrollIntoView(true);", DynamicTable)
time.sleep(2)

rows = len(driver.find_elements(By.CSS_SELECTOR, "table#taskTable>tbody>tr"))
column = len(driver.find_elements(By.CSS_SELECTOR, "table#taskTable>thead>tr>th"))

for r in range(1,rows+1):
    #print('reached inside parent row loop')
    browser = driver.find_element(
        By.CSS_SELECTOR,"table#taskTable>tbody>tr:nth-child("+str(r)+")>td:nth-child(1)").text
    if browser == 'Internet Explorer':
        #print('reached inside row loop')
        for c in range(1, column+1):
            #print('reached inside column loop')
            browserData = driver.find_elements(By.CSS_SELECTOR,"table#taskTable>tbody>tr:nth-child("+str(r)+")>td:nth-child("+str(c)+")")
            for data in browserData:
                print(data.text)
        break
