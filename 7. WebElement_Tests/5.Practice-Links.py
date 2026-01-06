import re
import time

import requests
from selenium import webdriver
from selenium.webdriver.common.by import By
from requests import request

driver = webdriver.Chrome()
driver.implicitly_wait(10)
driver.maximize_window()

driver.get("https://testautomationpractice.blogspot.com/")

allLinks = driver.find_elements(By.XPATH,"//a[contains(@href,'http')]")
broken_link_count = 0
valid_link_count = 0

for link in allLinks:
    url = link.get_attribute('href')
    try:
        res = requests.head(url)
    except:
        None
    if res.status_code >= 400:
        print(url + " is broken link")
        broken_link_count+=1
    else:
        print(url + " is valid link")
        valid_link_count+=1

print("Total broken links on page are: ", broken_link_count)
print("Total valid links on page are: ", valid_link_count)

