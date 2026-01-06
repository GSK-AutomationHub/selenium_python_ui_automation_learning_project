import time
from selenium import webdriver
"""
We can run webdriver test without mentioning browserdriver executable path, by
keeping browser driver inside default python location inside 'Script' folder
"""

driverC = webdriver.Chrome()
driverC.get("https://www.youtube.com/watch?v=FXKQBeNxAjQ")
time.sleep(1)
driverC.close()

# driverE = webdriver.Edge()
# driverE.get("https://www.youtube.com/watch?v=FXKQBeNxAjQ")
# time.sleep(1)
# driverE.close()

# driverF = webdriver.Firefox()
# driverF.get("https://www.youtube.com/watch?v=FXKQBeNxAjQ")
# time.sleep(1)
# driverF.close()