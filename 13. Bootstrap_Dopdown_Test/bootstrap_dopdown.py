import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

serv_obj = Service("C:\\Drivers\\chromedriver-win64\\chromedriver.exe")
ops = webdriver.ChromeOptions()
ops.add_argument("--headless")
# driver = webdriver.Chrome(service=serv_obj, options=ops)
driver = webdriver.Chrome(service=serv_obj)
driver.implicitly_wait(10)
driver.maximize_window()

driver.get("https://seleniumpractise.blogspot.com/2016/08/bootstrap-dropdown-example-for-selenium.html")
# billing_country_section = driver.find_element(By.XPATH,"//label[@for='billing_country']")
# print(billing_country_section.location) #{'x': 466, 'y': 2020}
# driver.execute_script("arguments[0].scrollIntoView(true)",billing_country_section)
dropdown = driver.find_element(By.CSS_SELECTOR,"button#menu1")
dropdown.click()
options = driver.find_elements(By.XPATH,"//div[@class='dropdown open']//descendant::a")
time.sleep(2)
for option in options:
    if option.text == 'JavaScript':
        print(option.text)
        option.click()
        break
time.sleep(2)
act_title = driver.title
print(act_title)
exp_title = "Automation - Selenium WebDriver tutorial Step by Step"
print('Test Passed') if act_title == exp_title else print('Test Failed')