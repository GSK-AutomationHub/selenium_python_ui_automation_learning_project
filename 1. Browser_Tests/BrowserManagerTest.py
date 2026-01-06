import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.edge.service import Service as EdgeService
from webdriver_manager.microsoft import EdgeChromiumDriverManager
from selenium.webdriver.firefox.service import Service as FirefoxService
from webdriver_manager.firefox import GeckoDriverManager


# driver1 = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))
# driver1.maximize_window()
# driver1.get("https://www.python.org/")
# time.sleep(2)
#
# driver2 = webdriver.Edge(service=EdgeService(EdgeChromiumDriverManager().install()))
# driver2.maximize_window()
# driver2.get("https://www.python.org/")
# time.sleep(2)

driver = webdriver.Firefox(service=FirefoxService(GeckoDriverManager().install()))
driver.maximize_window()
driver.get("https://www.python.org/")
time.sleep(2)
driver.quit()