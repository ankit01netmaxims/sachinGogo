from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
import time

driver = webdriver.Chrome()
driver.get("https://gogotaxi.imaxims.com/auth/login?redirect=%2Fdrivers%3Fshow%3DPENDING")
driver.maximize_window()

login = EC.presence_of_element_located((By.XPATH, "/html/body/div[2]/div/form/div[2]/button"))
# WebDriverWait(driver, 10).until(login).click()

time.sleep(5)