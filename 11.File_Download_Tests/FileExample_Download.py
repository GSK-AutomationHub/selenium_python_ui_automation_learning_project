import time

from selenium import webdriver
from selenium.webdriver.common.by import By
import os
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

location = os.getcwd()


def setup_chrome():
    from selenium.webdriver.chrome.service import Service
    serv_obj = Service('C:\\Drivers\\chromedriver-win64\\chromedriver.exe')
    preferences = {"download.default_directory": location}
    ops = webdriver.ChromeOptions()
    ops.add_experimental_option("prefs", preferences)
    ops.add_argument("--disable-notification")
    driver = webdriver.Chrome(service=serv_obj, options=ops)
    driver.implicitly_wait(10)
    driver.maximize_window()
    return driver


def resolve_frame(driver,frame):
    driver.switch_to.frame(frame)
    driver.find_element(By.CSS_SELECTOR, "div#dismiss-button").click()
    driver.switch_to.default_content()

driver = setup_chrome()
driver.get("https://file-examples.com/index.php/sample-documents-download/sample-doc-download/")
try:
    iframe_Popup = driver.find_element(By.ID,"ad_iframe")
    if iframe_Popup.is_displayed():
        driver.switch_to.frame(iframe_Popup)
        resolve_frame(driver, iframe_Popup)
    else:
        myWait = WebDriverWait(driver, 10)
        downloadFileOption1 = myWait.until(
            EC.visibility_of_element_located((By.XPATH, "//a[contains(text(),'Download')][1]")))
        downloadFileOption1.click()
except Exception as e:
    print("The error is: ",e)


else:
    myWait = WebDriverWait(driver,10)
    downloadFileOption1 = myWait.until(EC.visibility_of_element_located((By.XPATH,"//a[contains(text(),'Download')][1]")))
    downloadFileOption1.click()


driver.close()

