from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from faker import Faker
import time

# Initialize Faker for random data
fake = Faker()

# Create fake supplier details
subcategory_name = fake.word()
# supplier_email = fake.email()
# supplier_number = fake.phone_number()

# Launch Chrome
driver = webdriver.Chrome()
driver.get("https://amarsolution.com/login")
driver.maximize_window()

try:
    # LOGIN
    WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.NAME, "email")))
    driver.find_element(By.NAME, "email").send_keys("Tazbid")
    driver.find_element(By.NAME, "password").send_keys("Tazbid@2025")
    driver.find_element(By.CSS_SELECTOR, 'button[type="submit"]').click()
    print("Logged in successfully.")

    # NAVIGATE TO PRODUCTS
    WebDriverWait(driver, 2).until(
        EC.element_to_be_clickable((By.LINK_TEXT, "Products"))
    ).click()


    # CLICK PRODUCT_SUBCATEGORY LINK
    WebDriverWait(driver, 2).until(
        EC.element_to_be_clickable((By.LINK_TEXT, "Sub Categories"))
    ).click()

    # CLICK ADD NEW SUBCATEGORY
    add_subcategory_btn = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable(
            (By.XPATH, "//button[.//span[text()='Add New Subcategory']]")
        )
    )
    add_subcategory_btn.click()
    print("Clicked Add New Subcategory button.")

    from faker import Faker
    from selenium.webdriver.common.by import By
    from selenium.webdriver.support.ui import WebDriverWait
    from selenium.webdriver.support import expected_conditions as EC
    from selenium.webdriver.common.keys import Keys
    import random
    import time

    fake = Faker()


    # def generate_phone():
    #     return "01" + "".join([str(random.randint(0, 9)) for _ in range(9)])  # 11 digits


    subcategory_name = fake.word()
    # supplier_email = fake.email()
    # supplier_phone = generate_phone()


    def safe_fill(locator, value):
        try:
            field = WebDriverWait(driver, 10).until(
                EC.visibility_of_element_located(locator)
            )
            driver.execute_script("arguments[0].scrollIntoView(true);", field)
            field.clear()
            field.send_keys(value)
            print(f"✅ Filled {locator}: {value}")
        except Exception as e:
            print(f"❌ Could not fill {locator}: {e}")


    # --- Fill Subcategory Name ---
    safe_fill((By.NAME, "name"), subcategory_name)

    # # --- Fill Email ---
    # safe_fill((By.NAME, "email"), supplier_email)
    #
    # # --- Fill Phone ---
    # phone_input = WebDriverWait(driver, 10).until(
    #     EC.visibility_of_element_located((By.CSS_SELECTOR, "input[placeholder='Mobile']"))
    # )
    # driver.execute_script("arguments[0].scrollIntoView(true);", phone_input)
    # phone_input.clear()
    # phone_input.send_keys(supplier_phone)
    # print(f"✅ Filled phone: {supplier_phone}")

    # --- Click Save ---
    save_btn = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//button[contains(text(), 'Save')]"))
    )
    driver.execute_script("arguments[0].click();", save_btn)
    print("✅ Category saved successfully!")

    # Optional: wait and verify
    time.sleep(3)
    if subcategory_name in driver.page_source:
        print(f"🎉 Subcategory added: {subcategory_name}")
    else:
        print("⚠️ Subcategory not found. Check locators or form submission.")

    print(f"Subcategory added: {subcategory_name}")

except Exception as e:
    print("Error during automation:", e)

# Keep browser open for 10 seconds to verify
time.sleep(10)
driver.quit()
