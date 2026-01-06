from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from faker import Faker
import random
import time

# Initialize Faker
fake = Faker()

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

    # WAIT FOR DASHBOARD TO LOAD
    WebDriverWait(driver, 15).until(EC.presence_of_element_located((By.TAG_NAME, "body")))
    time.sleep(2)

    # CHECK & SWITCH TO IFRAME
    iframes = driver.find_elements(By.TAG_NAME, "iframe")
    if len(iframes) > 0:
        driver.switch_to.frame(iframes[0])
        print("🔄 Switched to iframe.")
    else:
        print("No iframe found.")

    # CLICK EXPENSES
    safe_click((By.LINK_TEXT, "Expenses"))

    # CLICK EXPENSES LIST
    safe_click((By.LINK_TEXT, "Expense Type"))

    # # CLICK ADD NEW EXPENSE
    # safe_click((By.ID, "addNew"))
    #
    # print("Opened Add New Expense Form")

    # FILL EXPENSE TYPE
    expense_type = fake.word()
    safe_fill((By.NAME, "expense_type"), expense_type)

    # # FILL EXPENSE AMOUNT
    # expense_amount = random.randint(1, 999)
    # safe_fill((By.NAME, "amount"), str(expense_amount))

    # CLICK SAVE
    safe_click((By.XPATH, "//button[contains(text(), 'Save')]"))

    print("✅ Expense Type saved successfully!")

    # VERIFY
    time.sleep(3)
    if expense_type in driver.page_source:
        print(f"🎉 Added Expense Type: {expense_type}")
    else:
        print("⚠️ Could not verify expense. Maybe redirect delay?")

except Exception as e:
    print("Error during automation:", e)

time.sleep(5)
driver.quit()
