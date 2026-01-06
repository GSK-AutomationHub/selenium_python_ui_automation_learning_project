import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

# creating driver object
serv_obj = Service("C:\\Drivers\\chromedriver-win64\\chromedriver.exe")
driver = webdriver.Chrome()
driver.maximize_window()

# Launching the automation practice website
driver.get("http://www.automationpractice.pl/index.php")

# Locating Single Web-element using basic locators & find_element method
print(driver.title)
txtSearch1 = driver.find_element(By.ID,"search_query_top")
txtSearch1.send_keys('Laptop')
time.sleep(1)
txtSearch1.clear()
txtSearch1 = (driver.find_element(By.NAME,"search_query"))
txtSearch1.send_keys('Mousepad')
time.sleep(1)
txtSearch1.clear()

driver.find_element(By.LINK_TEXT,"Contact us").click()
# driver.find_element(By.PARTIAL_LINK_TEXT,"Cont").click()
print(driver.title)
driver.find_element(By.CSS_SELECTOR,"img.logo").click()
time.sleep(1)
print(driver.title)

# Locating multiple Web-elements using basic locators & & find_elements method
sliders = driver.find_elements(By.CLASS_NAME,"homeslider-container")
print(len(sliders))

Links = driver.find_elements(By.TAG_NAME,"a")
print(len(Links))