import time

from selenium import webdriver
from selenium.webdriver import ActionChains, Keys
#from selenium.webdriver.common import keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.implicitly_wait(10)
myWait = WebDriverWait(driver,10,poll_frequency=2,ignored_exceptions=[Exception])
driver.maximize_window()

driver.get("https://testautomationpractice.blogspot.com/")
act = ActionChains(driver)
sample_text = "Swami Samartha"

source = driver.find_element(By.ID,"name")
source.send_keys(sample_text)
target = driver.find_element(By.ID,"email")
# time.sleep(2)

# select test cntrl + A
act.key_down(Keys.CONTROL).send_keys('a').key_up(Keys.CONTROL).perform()
# copy test cntrl + C
act.key_down(Keys.CONTROL).send_keys('c').key_up(Keys.CONTROL).perform()
# tab
time.sleep(1)
act.send_keys(Keys.TAB).perform()
time.sleep(1)
# paste text
act.key_down(Keys.CONTROL).send_keys('v').key_up(Keys.CONTROL).perform()
time.sleep(2)
print(target.get_property('value'))