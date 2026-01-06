import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver import ActionChains

Ops = webdriver.ChromeOptions()
Ops = Ops.add_argument("--disabled-notification")
srv_obj = Service("C:\\Drivers\\chromedriver-win64\\chromedriver.exe")
driver = webdriver.Chrome(service=srv_obj, options=Ops)
act = ActionChains(driver)

#App Launch
driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
driver.implicitly_wait(10)
driver.maximize_window()

#App Login
username = driver.find_element(By.NAME,"username")
password = driver.find_element(By.NAME,"password")
loginBtn = driver.find_element(By.XPATH,"//button[@type='submit']")
username.send_keys('Admin')
password.send_keys('admin123')
loginBtn.click()
time.sleep(3)

# Alert handling
#driver.switch_to.alert.dismiss()

# Access User Menu
adminMenu = driver.find_element(By.XPATH,"//span[text()='Admin']")
adminMenu.click()
userMgmtMenu = driver.find_element(By.XPATH,"//span[normalize-space()='User Management']")
userMgmtMenu.click()
usersMenu = driver.find_element(By.XPATH,"//a[text()='Users']")
usersMenu.click()
#act.move_to_element(userMgmtMenu).move_to_element(usersMenu).click().perform()

# Scroll to table view
tableView = driver.find_element(By.XPATH,"//div[contains(@class,'orangehrm-horizontal-padding')]")
driver.execute_script("arguments[0].scrollIntoView(true);",tableView )
time.sleep(3)

# Identify ESS user role
rows = len(driver.find_elements(By.XPATH,"//div[@class='oxd-table-card']"))
columns = driver.find_elements(By.XPATH,"//div[contains(@class,'oxd-table-th')]")
print(rows,len(columns))
print(f"Total table columns are {len(columns)} namely ...",)
for column in columns:
    print(column.text)

employees =[]

for r in range(2,rows+1):
    userRole = driver.find_element(By.XPATH,"//div[@class='oxd-table-card']["+str(r)+"]//div[starts-with(@class,'oxd-table-cell')][3]/div").text
    #print(userRole)
    if userRole == 'ESS':
        employeeName = driver.find_element(By.XPATH,"//div[@class='oxd-table-card']["+str(r)+"]//div[starts-with(@class,'oxd-table-cell')][4]/div").text
        employees.append(employeeName)


if len(employees) > 0:
    print("Employees in ESS user roles are as below ...")
    print("Total ", len(employees))
    for emp in employees:
        print(emp)

else:
    print("No ESS role employees found")
