import re
import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

driver = webdriver.Chrome()
driver.implicitly_wait(10)
driver.maximize_window()

driver.get("https://testautomationpractice.blogspot.com/")

dropdown = Select(driver.find_element(By.CSS_SELECTOR,"select#country"))
dropdown.select_by_value('germany')
dropdown_value = driver.find_element(By.CSS_SELECTOR,"select#country")
print("selected country is: ", dropdown_value.get_property('value'))

time.sleep(3)
country = 'INDIA'
droplist_options = dropdown.options
print("Total country options available: ", len(droplist_options))

for option in droplist_options:
    if re.search(country,option.text,re.IGNORECASE):
        option.click()
        break
print("selected country is: ", dropdown_value.get_property('value'))
time.sleep(3)

driver.quit()