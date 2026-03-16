from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
import time

latitude = 10.732398324476446 
longitude = 106.69920842785045
accuracy = 1000 # exactly gps

chrome_options = Options()
chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
chrome_options.add_experimental_option("useAutomationExtension", False)

driver = webdriver.Chrome(options=chrome_options)

driver.execute_cdp_cmd(
    "Emulation.setGeolocationOverride",
    {
        "latitude": latitude,
        "longitude": longitude,
        "accuracy": accuracy
    }
)

driver.get("https://elit.tdtu.edu.vn/diem-danh/affaf2c62104a4816855b7de5d949067b")

time.sleep(20)

driver.quit()