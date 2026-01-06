from selenium import webdriver
from selenium.webdriver.firefox.service import Service
from selenium.webdriver.firefox.options import Options

serv_obj = Service("C:\\Drivers\\geckodriver.exe")
options = Options()
options.binary_location = r'C:\Program Files\Mozilla Firefox\firefox.exe'
driver = webdriver.Firefox(service=serv_obj, options=options)

# to maximize browser window
driver.maximize_window()

# get() to launch app url in browser
driver.get("https://demo.nopcommerce.com/register")

# current_url to get url of current webpage
print(driver.current_url)

# tite to get title of current webpage
print(driver.title)

# page_source to get page source of current webpage
print(driver.page_source)

driver.close()