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

driver.get("https://jqueryui.com/datepicker/")

# input data
year_exp = '2030'
month_exp = 'May'
date_exp = '24'


# if webelement not found even for valid locater then check if any iframe exists
iframe = driver.find_element(By.CSS_SELECTOR,"iframe.demo-frame")
driver.switch_to.frame(0)

# locate elements - datepicker & click on datepicker field
datePicker = driver.find_element(By.ID,"datepicker")
datePicker.click()

# set date simply using send keys method
datePicker.send_keys('05/15/2027')
time.sleep(1)
print("date set in datepicker is ", datePicker.get_property('value'))

# select year & month elements using while loop
# --> while loop used when range (where to stop) is unknown
while True:
    # locate elements -  year, month arrowBtn
    datePicker.clear()
    year_act = driver.find_element(By.CSS_SELECTOR, "span.ui-datepicker-year")
    month_act = driver.find_element(By.CSS_SELECTOR, "span.ui-datepicker-month")
    if year_act.text == year_exp and month_act.text == month_exp:
        year_act.click()
        month_act.click()
        break
    else:
        next_ArrowBtn = driver.find_element(By.XPATH, "//span[text()='Next']")
        #prev_ArrowBtn = driver.find_element(By.XPATH, "//span[text()='Prev']")
        next_ArrowBtn.click()

# select date
dates = driver.find_elements(By.CSS_SELECTOR, "table.ui-datepicker-calendar>tbody>tr>td>a")
for date in dates:
    if date.text == date_exp:
        date.click()

print("expected date was", month_exp,date_exp,year_exp)
print("date set in datepicker is ", datePicker.get_property('value'))

# date selection using dropdown fields
