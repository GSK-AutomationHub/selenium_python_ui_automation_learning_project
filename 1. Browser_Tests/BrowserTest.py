import time

from selenium import webdriver
from selenium.webdriver.firefox.service import Service
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.edge.service import Service

browser_option = 'firefox'

if browser_option == 'edge':
    serv_obj1 = Service("C:\\Drivers\\msedgedriver.exe")
    driver = webdriver.Edge(service=serv_obj1)
    driver.maximize_window()
    driver.get("https://www.python.org/")
    time.sleep(2)
    driver.close()

elif browser_option == 'chrome':
    serv_obj2 = Service("C:\\Drivers\\chromedriver-win64\\chromedriver.exe")
    driver = webdriver.Chrome(service=serv_obj2)
    driver.maximize_window()
    driver.get("https://www.python.org/")
    time.sleep(2)
    driver.close()

elif browser_option == 'firefox':
    serv_obj3 = Service("C:\\Drivers\\geckodriver.exe")
    print(id(serv_obj3))
    options = Options()
    options.binary_location = r'C:\Program Files\Mozilla Firefox\firefox.exe'
    driver = webdriver.Firefox(service=serv_obj3, options=options)
    driver.maximize_window()
    driver.get("https://www.python.org/")
    time.sleep(2)
    driver.close()

else:
    print("Invalid browser option submitted!")