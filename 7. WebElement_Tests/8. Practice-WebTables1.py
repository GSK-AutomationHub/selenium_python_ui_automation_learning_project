import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver import ActionChains
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support import expected_conditions as EC

serv_obj = Service("C:\\Drivers\\chromedriver-win64\\chromedriver.exe")
driver = webdriver.Chrome(service=serv_obj)
driver.implicitly_wait(10)
myWait = WebDriverWait(driver,10,poll_frequency=2,ignored_exceptions=[Exception])
driver.maximize_window()

driver.get("https://testautomationpractice.blogspot.com/")

# To read web table first analyse table html structure -- > table/tbody/tr/td
StaticTable = driver.find_elements(By.XPATH,"//h2[starts-with(text(),'Static')]")
driver.execute_script("arguments[0].scrollIntoView(true);",StaticTable[0])

# Read total no of rows & columns of web-table
noOfRows = driver.find_elements(By.XPATH,"//table[@name='BookTable']//tr")
noOfColumns = driver.find_elements(By.XPATH,"//table[@name='BookTable']//tr[1]/th")

# To read table data write loop statement --> OuterLoop (rows list) & InnerLoop (column list)
   # as 1st row ll be always header info so start row loop count from 2nd index
   # since loop will not consider / count last ele  so modify last index for loop with +1

for r in range(2,len(noOfRows)+1):
    for c in range(1,len(noOfColumns)+1):
        data = driver.find_element(By.XPATH,"//table[@name='BookTable']//tr["+str(r)+"]/td["+str(c)+"]").text
        print(data,end='        ')
    print()

# To read condition based data from table e.g. list books return by author 'mukesh'
# table is matrix of row & column, i.e. tr[]td[] so use that logic
# logic - 1st to find matching author from author column using tr[variable]td[const] once author
#located, find bookname from reated column using tr[cost]td[]

count=0
for r in range(2, len(noOfRows)+1):
    authorName = driver.find_element(By.XPATH,"//table[@name='BookTable']//tr["+str(r)+"]/td[2]").text
    if authorName == 'Mukesh':
        bookName = driver.find_element(By.XPATH, "//table[@name='BookTable']//tr[" + str(r) + "]/td[1]").text
        count+=1
        print(f"Book {count} from author {authorName} is - {bookName}")

driver.quit()