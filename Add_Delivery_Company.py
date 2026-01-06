# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
# from faker import Faker
# import random
# import time
#
# # Initialize Faker
# fake = Faker()
#
# # Predefined Delivery Companies
# DELIVERY_COMPANIES = [
#     "Sundarban Courier Service",
#     "RedX Logistics",
#     "SA Paribahan",
#     "Pathao Courier",
#     "Paperfly",
#     "E-Courier"
# ]
#
# driver = webdriver.Chrome()
# driver.get("https://amarsolution.com/login")
# driver.maximize_window()
#
# def safe_click(locator, timeout=15):
#     element = WebDriverWait(driver, timeout).until(
#         EC.element_to_be_clickable(locator)
#     )
#     driver.execute_script("arguments[0].scrollIntoView(true);", element)
#     driver.execute_script("arguments[0].click();", element)
#     print(f"✅ Clicked: {locator}")
#
# def safe_fill(locator, value, timeout=15):
#     element = WebDriverWait(driver, timeout).until(
#         EC.visibility_of_element_located(locator)
#     )
#     driver.execute_script("arguments[0].scrollIntoView(true);", element)
#     element.clear()
#     element.send_keys(value)
#     print(f"✅ Filled {locator}: {value}")
#
# try:
#     # LOGIN
#     WebDriverWait(driver, 15).until(EC.presence_of_element_located((By.NAME, "email")))
#     driver.find_element(By.NAME, "email").send_keys("Tazbid")
#     driver.find_element(By.NAME, "password").send_keys("Tazbid@2025")
#     driver.find_element(By.CSS_SELECTOR, 'button[type="submit"]').click()
#     print("Logged in successfully.")
#
#     # WAIT FOR DASHBOARD LOAD
#     WebDriverWait(driver, 15).until(EC.presence_of_element_located((By.TAG_NAME, "body")))
#     time.sleep(2)
#
#     # CHECK & SWITCH TO IFRAME
#     iframes = driver.find_elements(By.TAG_NAME, "iframe")
#     if len(iframes) > 0:
#         driver.switch_to.frame(iframes[0])
#         print("🔄 Switched to iframe.")
#     else:
#         print("No iframe found.")
#
#     # --------------------------
#     # SCROLL TO SETTINGS SECTION
#     # --------------------------
#     driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
#     time.sleep(1)
#
#     # CLICK SETTINGS
#     safe_click((By.LINK_TEXT, "Settings"))
#     time.sleep(1)
#
#     # ------------------------------
#     # SCROLL TO DELIVERY COMPANY MENU
#     # ------------------------------
#     driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
#     time.sleep(1)
#
#     # CLICK DELIVERY COMPANY
#     safe_click((By.LINK_TEXT, "Delivery Company"))
#
#     # CLICK ADD NEW BUTTON
#     safe_click((By.ID, "add-btn"))
#
#     print("Opened Add New Delivery Company Form")
#
#     # FILL DELIVERY COMPANY USING YOUR LIST
#     delivery_company = random.choice(DELIVERY_COMPANIES)
#     safe_fill((By.ID, "modelname"), delivery_company)
#
#     # CLICK SAVE
#     safe_click((By.XPATH, "//button[contains(text(), 'Save')]"))
#
#     print("✅ Delivery company saved successfully!")
#
#     # VERIFY
#     time.sleep(3)
#     if delivery_company in driver.page_source:
#         print(f"🎉 Added Delivery Company: {delivery_company}")
#     else:
#         print("⚠️ Could not verify company. Page might need refresh.")
#
# except Exception as e:

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from faker import Faker
import random
import time

# Initialize Faker
fake = Faker()

# Predefined Delivery Companies
DELIVERY_COMPANIES = [
    "Sundarban Courier Service",
    "RedX Logistics",
    "SA Paribahan",
    "Pathao Courier",
    "Paperfly",
    "E-Courier"
]

driver = webdriver.Chrome()
driver.get("https://amarsolution.com/login")
driver.maximize_window()

def safe_click(locator, timeout=15):
    element = WebDriverWait(driver, timeout).until(
        EC.element_to_be_clickable(locator)
    )
    driver.execute_script("arguments[0].scrollIntoView(true);", element)
    driver.execute_script("arguments[0].click();", element)
    print(f"✅ Clicked: {locator}")

def safe_fill(locator, value, timeout=15):
    element = WebDriverWait(driver, timeout).until(
        EC.visibility_of_element_located(locator)
    )
    driver.execute_script("arguments[0].scrollIntoView(true);", element)
    element.clear()
    element.send_keys(value)
    print(f"✅ Filled {locator}: {value}")

try:
    # LOGIN
    WebDriverWait(driver, 15).until(EC.presence_of_element_located((By.NAME, "email")))
    driver.find_element(By.NAME, "email").send_keys("Tazbid")
    driver.find_element(By.NAME, "password").send_keys("Tazbid@2025")
    driver.find_element(By.CSS_SELECTOR, 'button[type="submit"]').click()
    print("Logged in successfully.")

    # WAIT FOR DASHBOARD
    WebDriverWait(driver, 15).until(
        EC.presence_of_element_located((By.TAG_NAME, "body"))
    )
    time.sleep(2)

    # SWITCH TO IFRAME IF EXISTS
    iframes = driver.find_elements(By.TAG_NAME, "iframe")
    if len(iframes) > 0:
        driver.switch_to.frame(iframes[0])
        print("🔄 Switched to iframe.")
    else:
        print("No iframe found.")

    # ---------------------------------------------------
    # 🔥 DIRECTLY OPEN THE DELIVERY COMPANY PAGE (Desired)
    # ---------------------------------------------------
    driver.get("https://amarsolution.com/delivery/index")
    print("➡️ Navigated to Delivery Company page")

    # WAIT FOR PAGE LOAD
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.ID, "add-btn"))
    )

    # CLICK ADD NEW DELIVERY COMPANY
    safe_click((By.ID, "add-btn"))

    print("Opened Add New Delivery Company Form")

    # FILL DELIVERY COMPANY USING YOUR LIST
    delivery_company = random.choice(DELIVERY_COMPANIES)
    safe_fill((By.ID, "modelname"), delivery_company)

    # CLICK SAVE
    safe_click((By.XPATH, "//button[contains(text(), 'Save')]"))

    print("✅ Delivery company saved successfully!")

    # VERIFY
    time.sleep(3)
    if delivery_company in driver.page_source:
        print(f"🎉 Added Delivery Company: {delivery_company}")
    else:
        print("⚠️ Could not verify company. Page might need refresh.")

except Exception as e:
    print("Error during automation:", e)

time.sleep(5)
driver.quit()

#     print("Error during automation:", e)
#
# time.sleep(5)
# driver.quit()
