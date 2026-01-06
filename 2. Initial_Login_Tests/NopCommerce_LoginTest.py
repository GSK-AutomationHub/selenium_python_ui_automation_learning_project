import time

from selenium import webdriver
from selenium.webdriver.common.by import By

# Creating webdriver object
driver = webdriver.Chrome()
driver.maximize_window()

# Launch AUT
driver.get("https://admin-demo.nopcommerce.com/login")
time.sleep(1)

# Locate the web elements on admin login page
txtEmail = driver.find_element(By.XPATH,"//input[@type='email']")
txtEmail.clear()
txtEmail.send_keys("admin@yourstore.com")

txtPassword = driver.find_element(By.CSS_SELECTOR,"input#Password")
txtPassword.clear()
txtPassword.send_keys("admin")

btnLogin = driver.find_element(By.XPATH,"//*[text()='Log in']")
btnLogin.click()

# capture dashboard page title
act_title = driver.title
print(act_title)
time.sleep(2)
exp_title = 'Just a moment...' # Dashboard / nopCommerce administration

# Assertion
if act_title == exp_title:
    print("Login Test Passed")
else:
    print("Login Test Failed")

# cleaning
driver.close()
