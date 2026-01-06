import time

from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

serv_obj = Service("C:\\Drivers\\msedgedriver.exe")
driver = webdriver.Edge(service=serv_obj)
driver.implicitly_wait(10) # implicit wait
myWait = WebDriverWait(driver,10,poll_frequency=2,ignored_exceptions=[Exception])
driver.maximize_window()

driver.get("https://www.google.com/")
search=driver.find_element(By.CSS_SELECTOR,"textarea#APjFqb")
search.send_keys("demo-nopcommerce")
search.submit() # keyboard enter

# Sadguru_link = driver.find_element(By.XPATH,"//h3[contains(text(),'Official Website')]")
# time.sleep(5) # time.sleep not a webdriver method, its from python libb
# Sadguru_link.click()

# sadguru_link = myWait.until(EC.presence_of_element_located(
#     (By.XPATH,"//h3[contains(text(),'Official Website')]")))
# sadguru_link.click()

nopComm_link = myWait.until(EC.presence_of_element_located(
     (By.XPATH,"//h3[starts-with(text(),'nopCommerce')")))
nopComm_link.click()

