import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

driver = webdriver.Chrome()
driver.implicitly_wait(10)
driver.maximize_window()

driver.get("https://www.hyrtutorials.com/p/frames-practice.html")
driver.switch_to.frame('frm3')
dropdown = Select(driver.find_element(By.ID,"selectnav1"))
textfield = driver.find_element(By.CSS_SELECTOR,"input#name")
textfield.send_keys('iframe testing')
print(driver.title)
driver.switch_to.frame('frm1')
driver.switch_to.default_content()
