from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.firefox.service import Service
from selenium.webdriver.firefox.options import Options

serv_obj = Service("C:\\Drivers\\geckodriver.exe")
options = Options()
options.binary_location = r'C:\Program Files\Mozilla Firefox\firefox.exe'
driver = webdriver.Firefox(service=serv_obj, options=options)
driver.maximize_window()

# get() to launch app url in browser
driver.get("https://demo.nopcommerce.com/register")

# is.displayed & is.selected
SearchBox = driver.find_element(By.ID,"small-searchterms")
print(SearchBox.is_displayed())

RadioBtn_Male = driver.find_element(By.CSS_SELECTOR,"input#gender-male")
RadioBtn_Female = driver.find_element(By.CSS_SELECTOR,"input#gender-female")

print(" -------- Before Gender Radio Button Selection -------- ")

print("Is Gender radio button Enabled?")
print("Male radio button: ", RadioBtn_Male.is_enabled())
print("Female radio button: ", RadioBtn_Female.is_enabled())

print("Is Gender radio button Selected?")
print("Male radio button: ", RadioBtn_Male.is_selected())
print("Female radio button: ", RadioBtn_Female.is_selected())

print(" -------- After Gender Radio Button Selection -------- ")
RadioBtn_Female.click()
print("Is Gender radio button Selected?")
print("Female radio button: ", RadioBtn_Female.is_selected())
print("Male radio button: ", RadioBtn_Male.is_selected())

driver.close()