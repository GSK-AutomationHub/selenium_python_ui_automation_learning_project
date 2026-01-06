from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://demo.nopcommerce.com/login")
driver.maximize_window()

# text --> only used when web ele has 'inner text' present
LoginBtn = driver.find_element(By.XPATH,"//button[text()='Log in']")
print(LoginBtn.text)
print(LoginBtn.get_attribute('text'))

# get_attribute() --> used to get value of any attribute of web
print(LoginBtn.get_attribute('type'))

SearchBox = driver.find_element(By.ID,"small-searchterms")
SearchBox.send_keys("Laptop")
print(SearchBox.get_property('value'))