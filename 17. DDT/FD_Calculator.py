import time

from selenium import webdriver
from selenium.webdriver import Keys
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from Utilites import ExlUtils

serv_obj = Service("C:\\Drivers\\chromedriver-win64\\chromedriver.exe")
ops = webdriver.ChromeOptions()
ops.add_argument("--disable-notifications")
driver = webdriver.Chrome(service=serv_obj, options=ops)
driver.implicitly_wait(10)
driver.maximize_window()

appUrl = 'https://www.moneycontrol.com/fixed-income/calculator/yes-bank/fixed-deposit-calculator-YB-BYB001.html?classic=true'
driver.get(appUrl)
file = ".\\ReadWriteFile.xlsx"

# page web-elements
principal = driver.find_element(By.ID, "principal")
ROI = driver.find_element(By.ID, "interest")
tenure = driver.find_element(By.ID, "tenure")
tensure_Period = driver.find_element(By.ID, "tenurePeriod")
period_drp = Select(tensure_Period)
frequency = driver.find_element(By.ID, "frequency")
frequency_drp = Select(frequency)

# read data from excel
excelData = ExlUtils.read_save_all_data(file, "Sheet2")
params = ["principal", "ROI", "tenure", "tensure_Period", "period_drp", "frequency_drp", "actual_return"]
act_return = None


def set_param_data(record):
    i, j = 0, 0
    if record == 1:
        j = 0
    elif record == 2:
        j = 6
    elif record == 3:
        j = 12
    else:
        print("Invalid record")
    while i != 6:
        params[i] = excelData[j]
        i += 1
        j += 1


def pass_param_data():
    global params
    principal.send_keys((params[0]))
    ROI.send_keys(params[1])
    tenure.send_keys(params[2])
    tensure_Period.click()
    period_drp.select_by_visible_text(params[3])
    frequency.click()
    frequency_drp.select_by_visible_text(params[4])
    calculateBtn = driver.find_element(By.XPATH, "//a[contains(@onclick, 'fdMatVal')]")
    calculateBtn.click()
    actual_return = driver.find_element(By.CSS_SELECTOR, "span#resp_matval>strong")
    global act_return
    act_return = actual_return.text


def assertion(record):
    global act_return, params
    ExlUtils.write_data_to_excel(file, "Sheet2", record+1, 7, act_return)
    if float(params[5]) == float(act_return):
        print("Test Passed ")
        ExlUtils.write_data_to_excel(file, "Sheet2", record+1, 8, "Passed")
        ExlUtils.fill_green(file, "Sheet2", record+1, 8)
    else:
        print("Test Failed ")
        ExlUtils.write_data_to_excel(file, "Sheet2", record+1, 8, "Failed")
        ExlUtils.fill_red(file, "Sheet2", record+1, 8)
    clearBtn = driver.find_element(By.XPATH, "//a[contains(@onclick, 'fdcalcfrm')]")
    clearBtn.click()

activeSheet = ExlUtils.get_active_sheet(file,"Sheet2")
rows = ExlUtils.get_max_row(activeSheet)
print(rows)
record = 1
while record < int(rows):
    set_param_data(record)
    pass_param_data()
    assertion(record)
    record+=1

ExlUtils.read_all_data(file,"Sheet2")
driver.quit()