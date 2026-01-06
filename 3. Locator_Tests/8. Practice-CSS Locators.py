import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

serv_obj = Service("C:\\Drivers\\chromedriver-win64\\chromedriver.exe")
driver = webdriver.Chrome(service=serv_obj)
driver.maximize_window()

driver.get("https://practice.expandtesting.com/dropdown")
time.sleep(2)

# driver.find_element(By.CSS_SELECTOR,"select#dropdown").click()
# time.sleep(1)
# driver.find_element(By.CSS_SELECTOR,"select#dropdown>option[value='2']").click()
# time.sleep(1)

options = driver.find_elements(By.CSS_SELECTOR,"select[onchange*='Element']>option")
print(len(options))
driver.find_element(By.CSS_SELECTOR,"select.form-control>option[value='20']").click()
time.sleep(1)
driver.find_element(By.CSS_SELECTOR,"option[value='20']+option").click()
time.sleep(1)

driver.find_element(By.CSS_SELECTOR,"select[name*='count']>option:nth-child(5)").click()
# droplist_selection = driver.find_element(By.CSS_SELECTOR,"select#country").text
# print(droplist_selection)

driver.find_element(By.CSS_SELECTOR,"div.container>div:nth-of-type(4) select>option:nth-last-child(12)").click()
time.sleep(1)
driver.find_element(By.XPATH,"//div[@class='container']//child::select[@id='country']//child::option//following-sibling::option[text()='Costa Rica']").click()
time.sleep(1)

# div.container>div:nth-of-type(4) select>option:nth-last-child(12)
# //div[@class='container']//child::select[@id='country']//child::option//following-sibling::option[text()='Costa Rica']
# //option[@value='SE']//preceding-sibling::option
# //option[@value='SE']//following-sibling::option