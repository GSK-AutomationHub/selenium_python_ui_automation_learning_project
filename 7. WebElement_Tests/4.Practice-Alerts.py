import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver import ActionChains
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support import expected_conditions as EC

serv_obj = Service("C:\\Drivers\\chromedriver-win64\\chromedriver.exe")
driver = webdriver.Chrome(service=serv_obj)
driver.implicitly_wait(10)
myWait = WebDriverWait(driver,10,poll_frequency=2,ignored_exceptions=[Exception])
driver.maximize_window()

driver.get("https://testautomationpractice.blogspot.com/")
snapshot_path = "/Snapshots\\"

Alert_Section = driver.find_element(By.XPATH,"//h2[starts-with(text(),'Alert')]")
driver.execute_script("arguments[0].scrollIntoView(true);",Alert_Section)
#Alerts = driver.find_elements(By.CSS_SELECTOR,"button[id$='Btn'][onclick^='myFunction']")
#print(len(Alerts))

# simple alert
print("--------------------- Simple-Alert Test Started ---------------------")
# The code below is wrong as 'Alerts' are not web-element & can not be located using find_element method,
# we need to use driver.switch_to.alert method to first switch from current view to alert to perform task
"""
alert = driver.find_element(By.CSS_SELECTOR,'button#alertBtn')
alert = myWait.until(EC.visibility_of_element_located((By.CSS_SELECTOR,"button#alertBtn")))"""
# -----------------------------------------------------------------------------------------
SimpleAlertBtn = driver.find_element(By.CSS_SELECTOR,"button#alertBtn")
SimpleAlertBtn.click()
time.sleep(2)
simple_alert = driver.switch_to.alert
print(simple_alert.text)
simple_alert.dismiss()

print("--------------------- Simple-Alert Test Completed ---------------------")

print("--------------------- Prompt-Alert Test Started ---------------------")
PromptAlertBtn = driver.find_element(By.CSS_SELECTOR,"button#promptBtn")
PromptAlertBtn.click()
time.sleep(2)
prompt_alert = driver.switch_to.alert
prompt_alert.send_keys("Jay Ho")
print(prompt_alert.text)
prompt_alert.accept()
time.sleep(2)
print("--------------------- Prompt-Alert Test Completed ---------------------")

print("--------------------- Popup Test Started ---------------------")

PopupBtn = driver.find_element(By.CSS_SELECTOR,"button#PopUp")
PopupBtn.click()
Popups = driver.window_handles
print(len(Popups))
for i in range(len(Popups)):
    driver.switch_to.window(Popups[i])
    time.sleep(1)
    print(driver.title)
    driver.close()
print("--------------------- Popup Test Completed ---------------------")