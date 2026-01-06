import time

from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.implicitly_wait(10)
myWait = WebDriverWait(driver,10,poll_frequency=2,ignored_exceptions=[Exception])
driver.maximize_window()

driver.get("https://testautomationpractice.blogspot.com/")
action = ActionChains(driver)
snapshot_path = "/Snapshots\\"

''' 3 types pf scrolling are as below ...
1. scroll till desired element
2. scroll to search element using scroll by pixel
3. scroll to page end, page up 
'''
# scroll till desired element
sliderSection = driver.find_element(By.XPATH,"//h2[text()='Slider']")
driver.execute_script("arguments[0].scrollIntoView(true);",sliderSection)
time.sleep(2)
print(sliderSection.location)

# scroll to top pf the page
driver.execute_script("window.scrollBy(0,-document.body.scrollHeight)")
time.sleep(2)

# scroll to search element using scroll by pixel
driver.execute_script("window.scrollBy(854,1820)","")
time.sleep(2)
scroll_vale = driver.execute_script("return window.pageYOffset;")
print("page scroll by pixel value: ", scroll_vale)

# scroll till page end
driver.execute_script("window.scrollBy(0,document.body.scrollHeight)")
time.sleep(2)