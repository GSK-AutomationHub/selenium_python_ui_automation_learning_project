import re
import time

from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.implicitly_wait(10)
myWait = WebDriverWait(driver,10,poll_frequency=2,ignored_exceptions=[Exception])
driver.maximize_window()

driver.get("https://testautomationpractice.blogspot.com/")
action = ActionChains(driver)
snapshot_path = "C:\\Selenium-Python\\selpyProject\\Snapshots\\"

# Mouse-Over Test
print("--------------------- Mouse-Over Test Started ---------------------")
MouseOverBtn = myWait.until(EC.presence_of_element_located((By.XPATH,"//button[text()='Point Me']")))
driver.execute_script("arguments[0].scrollIntoView(true);", MouseOverBtn)
action.move_to_element(MouseOverBtn).perform()
myWait.until(EC.visibility_of_element_located((By.CSS_SELECTOR,"div.dropdown-content>a:first-child")))
driver.save_screenshot(snapshot_path + "MouseOverTestResult.png")
MouseOverOptions = driver.find_elements(By.CSS_SELECTOR,"div.dropdown-content>a")
print("Mouse-Over Options captured are as below...")
for option in MouseOverOptions:
    print(option.text)
print("--------------------- Mouse-Over Test Completed ---------------------")

# Double-Click Test
print("--------------------- Double-Click Test Started ---------------------")
double_click_section = driver.find_element(By.XPATH, "//h2[text()='Double Click']")
driver.execute_script("arguments[0].scrollIntoView(true);", double_click_section)
CopyTestBtn = driver.find_element(By.XPATH,"//button[text()='Copy Text']")
if CopyTestBtn.is_displayed():
    action.double_click(CopyTestBtn).perform()
    copytextfield = myWait.until(EC.text_to_be_present_in_element_value(
        (By.CSS_SELECTOR, "input#field2"), 'Hello World!'))
    driver.save_screenshot(snapshot_path + "DoubleClickTestResult.png")
    copytextfield_value = driver.find_element(By.CSS_SELECTOR, "input#field2")
    print("The content from copy test field post double click: ", copytextfield_value.get_property('value'))
else:
    print("Copy Test Button not visible")

print("--------------------- Double-Click Test Completed ---------------------")

# Drag & Drop
print("--------------------- Drag & Drop Test Started ---------------------")
drag_drop_section = driver.find_element(By.XPATH,"//h2[text()='Drag and Drop']")
driver.execute_script("arguments[0].scrollIntoView(true);",drag_drop_section)
source_element = driver.find_element(By.CSS_SELECTOR,"div#draggable")
target_element = driver.find_element(By.CSS_SELECTOR,"div#droppable")

print("##### Before Drag & Drop Action #####")
print("Source Element Content: ", source_element.text)
print("Target Element Content: ", target_element.text)

action.drag_and_drop(source_element,target_element).perform()

print("##### After Drag & Drop Action #####")
print("Target Element Content: ", target_element.text)
driver.save_screenshot(snapshot_path + "Drag&DopTestResult.png")
print("--------------------- Drag & Drop Test Completed ---------------------")

# Right Click Test
print("--------------------- Right Click Test Started ---------------------")
search_text_field = driver.find_element(By.XPATH,"//input[starts-with(@id,'Wikipedia1')]")
action.send_keys_to_element(search_text_field, "Hello").perform()
action.context_click(search_text_field).perform()
driver.save_screenshot(snapshot_path + "RightClickTestResult.png")
print("--------------------- Right Click Test Completed ---------------------")

# Slider Test
print("--------------------- Slider Test Started ---------------------")
sliderSection = driver.find_element(By.XPATH,"//h2[text()='Slider']")
print(sliderSection.location)
driver.execute_script("window.scrollBy(854,1818)","")
scollValue = driver.execute_script("return window.pageYOffset;","")
print("No of pixel scroll down: ",scollValue)

slider_min = driver.find_element(By.XPATH,"//span[starts-with(@class, 'ui-slider-handle')][1]")
slider_max = driver.find_element(By.XPATH,"//span[starts-with(@class, 'ui-slider-handle')][2]")
price_range = driver.find_element(By.CSS_SELECTOR,"input#amount")
#slider_range = driver.find_element(By.CSS_SELECTOR,"div#slider-range")

print("Before Sliding ...")
print(slider_min.location)
print(slider_max.location)
print(price_range.get_property('value'))
driver.save_screenshot(snapshot_path + "before_sliding.png")

print("After Sliding ...")
action.drag_and_drop_by_offset(slider_min,50,0).perform()
action.drag_and_drop_by_offset(slider_max,-20,0).perform()
time.sleep(3)
print(slider_min.location)
print(slider_max.location)
print(price_range.get_property('value'))
driver.save_screenshot(snapshot_path + "after_sliding.png")



print("--------------------- Slider Test Completed ---------------------")

