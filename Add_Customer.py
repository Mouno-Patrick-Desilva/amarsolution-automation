from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from faker import Faker
import random
import time

# --- INITIALIZE FAKE DATA GENERATOR ---
fake = Faker()

def generate_phone():
    return "01" + "".join([str(random.randint(0, 9)) for _ in range(9)])  # 11 digits

def safe_fill(locator, value, field_name=""):
    try:
        field = WebDriverWait(driver, 10).until(EC.visibility_of_element_located(locator))
        driver.execute_script("arguments[0].scrollIntoView(true);", field)
        field.clear()
        field.send_keys(value)
        print(f"✅ Filled {field_name}: {value}")
    except Exception as e:
        print(f"❌ Could not fill {field_name}: {e}")

# --- START DRIVER ---
driver = webdriver.Chrome()
driver.get("https://amarsolution.com/login")
driver.maximize_window()

try:
    # --- LOGIN ---
    WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.NAME, "email"))).send_keys("Tazbid")
    driver.find_element(By.NAME, "password").send_keys("Tazbid@2025")
    driver.find_element(By.CSS_SELECTOR, 'button[type="submit"]').click()
    print("✅ Logged in successfully.")

    # --- NAVIGATE TO CUSTOMERS ---
    WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.LINK_TEXT, "Customers"))).click()
    WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.LINK_TEXT, "Customers List"))).click()

    # --- CLICK ADD NEW CUSTOMER ---
    add_customer_btn = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//button[.//span[text()='Add New Customer']]"))
    )
    add_customer_btn.click()
    print("🧾 Opened Add Customer form.")

    # --- GENERATE FAKE CUSTOMER DATA ---
    customer_name = fake.company()
    customer_email = fake.company_email()
    customer_address = fake.address().replace("\n", ", ")  # avoid line breaks
    customer_phone = generate_phone()

    # --- FILL FORM ---
    safe_fill((By.XPATH, "//input[@placeholder='Name']"), customer_name, "Name")
    safe_fill((By.XPATH, "//input[@placeholder='Email']"), customer_email, "Email")
    safe_fill((By.ID, "city"), customer_address, "Address")  # Using id='city' for address

    phone_input = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.XPATH, "//input[@placeholder='Mobile']"))
    )
    phone_input.clear()
    phone_input.send_keys(customer_phone)
    print(f"✅ Filled Phone: {customer_phone}")

    # --- CLICK SAVE ---
    save_btn = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//button[contains(text(), 'Save')]"))
    )
    driver.execute_script("arguments[0].click();", save_btn)
    print("💾 Clicked Save button.")

    # --- VERIFY SUCCESS ---
    try:
        success_alert = WebDriverWait(driver, 5).until(
            EC.visibility_of_element_located(
                (By.XPATH, "//*[contains(text(),'successfully') or contains(@class,'alert-success')]")
            )
        )
        print(f"🎉 Success message found: {success_alert.text}")
    except:
        # If no alert, check if the customer appears in list
        print("⏳ Waiting for customer list to reload...")
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.XPATH, f"//*[contains(text(), '{customer_name}')]"))
        )
        print(f"🎉 Customer added and visible in list: {customer_name}")

except Exception as e:
    print("❌ Error during automation:", e)

finally:
    time.sleep(5)
    driver.quit()
