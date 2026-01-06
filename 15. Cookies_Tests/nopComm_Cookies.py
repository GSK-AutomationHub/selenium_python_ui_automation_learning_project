import time

from selenium import webdriver
from selenium.webdriver import Keys
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

def get_driver_instance():
    serv_obj = Service("C:\\Drivers\\chromedriver-win64\\chromedriver.exe")
    driver = webdriver.Chrome(service=serv_obj)
    driver.implicitly_wait(10)
    driver.maximize_window()
    driver.get("https://demo.nopcommerce.com/")
    return driver

def print_cookies(driver):
    cookies = driver.get_cookies()
    print(len(cookies))
    for cookie in cookies:
        print(cookie.get('name'),":",cookie.get('value'))

def add_cookie(driver):
    driver.add_cookie({'domain':'demo.nopcommerce.com','httpOnly': False,
                        'name': '.Nop.Ganu','secure': True, 'value':'ago bai, he kay ata navin ani'})

def delete_cookie(driver,cookie_name):
    driver.delete_cookie(cookie_name)

driver = get_driver_instance()
print("------------ Before adding new cookie ------------  ")
print_cookies(driver)
print("------------ After adding new cookie ------------  ")
add_cookie(driver)
print_cookies(driver)
print("------------ Before deleting new cookie ------------  ")
delete_cookie(driver,'.Nop.Ganu')
print_cookies(driver)