import time

from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
import os
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

location = os.getcwd()
#print(location)


def setup_chrome():
    from selenium.webdriver.chrome.service import Service
    serv_obj = Service('C:\\Drivers\\chromedriver-win64\\chromedriver.exe')
    preferences = {"download.default_directory": location}
    x = {"profile.default_content_setting_values.notifications": 2}
    ops = webdriver.ChromeOptions()
    ops.add_argument("--disable-infobars")
    ops.add_argument("--disable-extensions")
    ops.add_argument("--disable-notifications")
    ops.add_experimental_option("excludeSwitches", ["enable-automation"])
    ops.add_experimental_option("prefs", x)
    ops.add_experimental_option("prefs", preferences)
    driver = webdriver.Chrome(service=serv_obj, options=ops)
    driver.implicitly_wait(10)
    driver.maximize_window()
    return driver


def resolve_frame(driver,frame):
    driver.switch_to.frame(frame)
    driver.find_element(By.CSS_SELECTOR, "div#dismiss-button").click()
    driver.switch_to.default_content()


def block_google_vignette(driver):
    """
    Blocks the 'google_vignette' element on a webpage using Selenium.
    Args:
        driver (WebDriver): The Selenium WebDriver instance.
    """
    try:
        vignette_element = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "#google_vignette"))
        )
        driver.execute_script("arguments[0].style.display = 'none';", vignette_element)
        print("Google vignette element successfully blocked.")
    except Exception as e:
        print(f"Error blocking Google vignette: {e}")

driver = setup_chrome()
driver.get("https://file-examples.com/index.php/sample-documents-download/sample-doc-download/")
act = ActionChains(driver)

try:
    searchBtn = driver.find_element(By.XPATH,"//input[@type='search']")
    driver.execute_script("arguments[0].scrollIntoView(true);",searchBtn)
    myWait = WebDriverWait(driver, 10)
    downloadFileOption1 = myWait.until(
        EC.presence_of_element_located((By.XPATH, "//a[contains(text(),'Download')][1]")))
    act.double_click(downloadFileOption1).perform()
    #block_google_vignette(driver)
    time.sleep(15)
except Exception as e:
    print("The error is: ",e)



