import time

from selenium import webdriver
from selenium.webdriver.common.by import By


driver = webdriver.Edge()
driver.maximize_window()
driver.get("https://money.rediff.com/gainers/bse/daily/groupa")
time.sleep(2)

# Highlight element function
def highlight(element):
    """Highlights (blinks) a Selenium Webdriver element"""
    driver = element._parent
    def apply_style(s):
        driver.execute_script("arguments[0].setAttribute('style', arguments[1]);",
                              element, s)
    original_style = element.get_attribute('style')
    apply_style("background: yellow; border: 2px solid red;")
    time.sleep(.3)
    apply_style(original_style)

# self
self_element= driver.find_element(By.XPATH,"//a[contains(text(),'Capri')]/self::a")
self_text = self_element.text
highlight(self_element)
time.sleep(2)
print(self_text)

# parent
parent_element = driver.find_element(By.XPATH,"//a[contains(text(),'Tata Power')]/parent::td")
parent_text = parent_element.text
highlight(parent_element)
time.sleep(2)
print(parent_text)

# ancestor
ancestor_element = driver.find_element(By.XPATH,"//a[contains(text(),'Tata Power')]/ancestor::tr")
ancestor_text = ancestor_element.text
print(ancestor_text)

child_elements = driver.find_elements(By.XPATH,"//a[contains(text(),'Tata Power')]/ancestor::tr/child::td")
print(len(child_elements))
x = "//a[contains(text(),'Tata Power')]/ancestor::tr/child::td[1]/child::a"
child_element = driver.find_element(By.XPATH, x)
child_text = child_element.text
print(child_text)

# following
following_elements = driver.find_elements(By.XPATH, "//a[contains(text(),'Tata Power')]/ancestor::tr/following::tr")
print("following elements of chosen element are :",len(following_elements))

following_siblings = driver.find_elements(By.XPATH, "//a[contains(text(),'Tata Power')]/ancestor::tr/following-sibling::tr")
print("following siblings of chosen element are :", len(following_siblings))

# preceding
preceding_elements = driver.find_elements(By.XPATH,"//a[contains(text(),'Tata Power')]/ancestor::tr/preceding::tr")
print("preceding elements of chosen element are :", len(preceding_elements))

preceding_siblings = driver.find_elements(By.XPATH,"//a[contains(text(),'Tata Power')]/ancestor::tr/preceding-sibling::tr")
print("preceding siblings of chosen element are :", len(preceding_siblings))

driver.close()