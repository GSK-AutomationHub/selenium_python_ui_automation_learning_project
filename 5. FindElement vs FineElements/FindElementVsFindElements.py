from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://demo.nopcommerce.com/login")
driver.maximize_window()

print(" -------- find_element 3 scenarios -------- ")

print(" scenario-1 : locator matching singe web element --> works correctly")
element1 = driver.find_element(By.CSS_SELECTOR,"input#small-searchterms")
element1.send_keys('Laptop')

print(" -------------------------------------------- ")

print (" scenario-2 : locator matching multiple web elements "
       "--> only 1st web ele get captured in variable")
element2 = driver.find_element(By.XPATH,"//div[@class='footer']//child::a")
print(element2.text)

print(" -------------------------------------------- ")

print (" scenario-3 : invalid locator --> 'no such element' exception thrown ")
# --> 'no such element' exception thrown
# element3 = driver.find_element(By.XPATH,"//button[text()='log']")
# print(element3.text)

print(" ############################################################################################# ")

print(" -------- find_elements 3 scenarios -------- ")

print("scenario-1 : locator matching singe web element "
      "--> 1st web ele get captured in list at 0th index ")
# --> 1st web ele get captured in list at 0th index but send_keys() method not available
# as its list item & not web ele
elements1 = driver.find_elements(By.CSS_SELECTOR,"input#small-searchterms")
elements1[0].clear()
elements1[0].send_keys('Laptop')

print(" -------------------------------------------- ")

print ("scenario-2 : locator matching multiple web elements") # --> works correctly
elements2 = driver.find_elements(By.XPATH,"//div[@class='footer']//child::a")
print(len(elements2))
for element in elements2:
    print(element.text)

print(" -------------------------------------------- ")

print (" scenario-3 : invalid locator -->  no error thrown, returns 0 ele")
elements3 = driver.find_elements(By.XPATH,"//div[@class='footr']//child::a")
print(len(elements3))