import re
import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.implicitly_wait(10)
driver.maximize_window()

driver.get("https://testautomationpractice.blogspot.com/")

def selectCheckbox1(day):
    checkbox = (driver.find_element(By.XPATH, "//input[@class='form-check-input' and @id='" + day + "']"))
    if not checkbox.is_selected():
        checkbox.click()
    print("The checkbox " + day + "  selected, True or false?", checkbox.is_selected())

 # handling case sensetive string in python --> lower(), upper(0, casefold(), re.search()
        # if checkbox.get_attribute('value') == day.lower():
        # if re.search(day,checkbox_value,re.IGNORECASE)
        # if day.casefold() == checkbox.get_attribute('value').casefold():

def selectCheckbox2(day):
    checkboxes = driver.find_elements(By.XPATH, "//input[@class='form-check-input' and @type='checkbox']")
    for checkbox in checkboxes:
       if checkbox.get_attribute('value') == day:
            checkbox.click()

def selectAllCheckboxes():
    checkboxes = driver.find_elements(By.XPATH, "//input[@type='checkbox' and contains(@id,'day')]")
    for checkbox in checkboxes:
        checkbox.click()

def selectLastIndexBaseCheckboxes(no):
    # select last 3 checkboxes
    # formula -> len(CB) - desired checkbox count = starting index in for range
    # so its --> 7 -3 = 5
    checkboxes = driver.find_elements(By.XPATH, "//input[@type='checkbox' and contains(@id,'day')]")
    for i in range(len(checkboxes)-no,len(checkboxes)):
        checkboxes[i].click()

def selectStartIndexBaseCheckboxes(no):
    # select first 3 checkboxes
    # formula -> in for range apply filter if i < 3 (or count/no of desired checkboxes)
    checkboxes = driver.find_elements(By.XPATH, "//input[@type='checkbox' and contains(@id,'day')]")
    for i in range(len(checkboxes)):
        if i < no:
            checkboxes[i].click()

# selectCheckbox1('monday')
# selectCheckbox2('friday')
# selectAllCheckboxes()
selectStartIndexBaseCheckboxes(3)
time.sleep(2)
driver.quit()
