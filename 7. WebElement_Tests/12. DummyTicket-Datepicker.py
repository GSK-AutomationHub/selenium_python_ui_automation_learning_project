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

driver.get("https://www.dummyticket.com/dummy-ticket-for-visa-application/")
print(driver.title)

# wait till page loads
app_log = myWait.until(EC.visibility_of_element_located((By.CSS_SELECTOR,"a.navbar-logo-wrap")))
print(app_log.get_attribute('alt'))

# scroll till passenger details section
passenger_details = driver.find_element(By.CSS_SELECTOR,"div.woocommerce-billing-fields")
print(passenger_details.location)
driver.execute_script("window.scrollBy(104,710)","")
scroll_value = driver.execute_script("return window.pagYOffset;")

# input data
year_exp = '1984'
month_exp = 'Feb'
date_exp = '11'

# if webelement not found even for valid locater then check if any iframe exists
# iframe = driver.find_element(By.CSS_SELECTOR,"iframe.demo-frame")
# driver.switch_to.frame(0)

# locate elements - datepicker & click on datepicker field
datePicker = driver.find_element(By.ID,"dob")
datePicker.click()


# select year & month elements using Select class
year = Select(driver.find_element(By.CSS_SELECTOR,"select.ui-datepicker-year"))
year.select_by_visible_text(year_exp)
month = Select(driver.find_element(By.CSS_SELECTOR,"select.ui-datepicker-month"))
month.select_by_visible_text(month_exp)

# date selection using dropdown fields
dates = driver.find_elements(By.CSS_SELECTOR, "table.ui-datepicker-calendar>tbody>tr>td>a")
for date in dates:
    if date.text == date_exp:
        date.click()

print("expected date was", month_exp,date_exp,year_exp)
print("date set in datepicker is ", datePicker.get_property('value'))