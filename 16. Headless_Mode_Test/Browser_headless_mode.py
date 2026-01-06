import time
from selenium import webdriver
from selenium.webdriver import Keys
from selenium.webdriver.common.by import By

def chrome_headless_mode():
    from selenium.webdriver.chrome.service import Service
    serv_obj = Service("C:\\Drivers\\chromedriver-win64\\chromedriver.exe")
    ops = webdriver.ChromeOptions()
    ops.add_argument("--headless")
    driver = webdriver.Chrome(service=serv_obj, options=ops)
    driver.implicitly_wait(10)
    driver.maximize_window()
    return driver

def firefox_headless_mode():
    from selenium.webdriver.firefox.service import Service
    serv_obj = Service("C:\\Drivers\\geckodriver.exe")
    ops = webdriver.FirefoxOptions()
    ops.binary_location = r'C:\Program Files\Mozilla Firefox\firefox.exe'
    ops.add_argument("--headless")
    driver = webdriver.Firefox(service=serv_obj, options=ops)
    driver.implicitly_wait(10)
    driver.maximize_window()
    return driver

def edge_headless_mode():
    from selenium.webdriver.edge.service import Service
    serv_obj = Service("C:\\Drivers\\msedgedriver.exe")
    ops = webdriver.EdgeOptions()
    ops.add_argument("--headless")
    driver = webdriver.Edge(service=serv_obj, options=ops)
    driver.implicitly_wait(10)
    driver.maximize_window()
    return driver

def window_switching(driver):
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

def window_handles(driver):
    windows = driver.window_handles
    print(len(windows))

    i = len(windows) -1
    while i != -1 :
        driver.switch_to.window(windows[i])
        time.sleep(1)
        print(driver.title)
        i-=1
        driver.close()

    print('reached out of while loop')


# driver = chrome_headless_mode()
driver = firefox_headless_mode()
# driver = edge_headless_mode()
window_switching(driver)
window_handles(driver)