from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import random
import time
import traceback

# ----------------------------
# CONFIG
# ----------------------------
LOGIN_URL = "https://amarsolution.com/login"
CREATE_PRODUCT_URL = "https://amarsolution.com/v5-products/create"
EMAIL = "Tazbid"
PASSWORD = "Tazbid@2025"

# Dropdown placeholders
PLACEHOLDERS = {
    "category": "Choose Category",
    "unit": "Choose Unit",
    "brand": "Choose Brand"
}

# ----------------------------
# INIT
# ----------------------------
print("=" * 60)
print("🚀 STARTING PRODUCT CREATION SCRIPT")
print("=" * 60)

driver = webdriver.Chrome()
driver.maximize_window()
wait = WebDriverWait(driver, 20)

# ----------------------------
# UTILITIES
# ----------------------------
def safe_click(locator, timeout=15):
    el = WebDriverWait(driver, timeout).until(EC.element_to_be_clickable(locator))
    driver.execute_script("arguments[0].scrollIntoView({block:'center'});", el)
    time.sleep(0.15)
    try:
        el.click()
    except:
        driver.execute_script("arguments[0].click();", el)
    print(f"✅ Clicked {locator}")

def safe_fill(locator, text, timeout=15):
    el = WebDriverWait(driver, timeout).until(EC.visibility_of_element_located(locator))
    driver.execute_script("arguments[0].scrollIntoView({block:'center'});", el)
    time.sleep(0.1)
    el.clear()
    el.send_keys(text)
    print(f"✅ Filled {locator} with '{text}'")

def click_and_select_by_placeholder(placeholder_text, wait_for_options=10, explicit_value=None):
    """
    Works for Category, Unit, Brand dropdowns based on placeholder span.
    """
    print(f"\n🔽 Opening dropdown: {placeholder_text}")
    try:
        xpath_dropdown_box = (
            f"//div[contains(@class,'multiselect__tags')][./span[contains(normalize-space(), '{placeholder_text}')]]"
        )
        dropdown_box = WebDriverWait(driver, 12).until(
            EC.element_to_be_clickable((By.XPATH, xpath_dropdown_box))
        )
        driver.execute_script("arguments[0].scrollIntoView({block:'center'});", dropdown_box)
        time.sleep(0.2)
        try:
            dropdown_box.click()
        except:
            driver.execute_script("arguments[0].click();", dropdown_box)
        print("  🖱️ Dropdown clicked")

        options_ul = WebDriverWait(driver, wait_for_options).until(
            EC.presence_of_element_located((By.XPATH, "//ul[contains(@class,'multiselect__content')]"))
        )
        time.sleep(0.2)

        option_lis = driver.find_elements(
            By.XPATH,
            "//ul[contains(@class,'multiselect__content')]//li[@role='option']"
        )
        if not option_lis:
            raise Exception("No options found in dropdown")

        candidates = []
        for li in option_lis:
            text = (li.text or "").strip()
            li_class = (li.get_attribute("class") or "").lower()
            if text and "disabled" not in li_class and \
               "no elements found" not in text.lower() and "list is empty" not in text.lower():
                candidates.append((li, text))

        if not candidates:
            raise Exception("No selectable options found")

        if explicit_value:
            selected_el = next((el for el, t in candidates if t.lower() == explicit_value.lower()), None)
            if not selected_el:
                raise Exception(f"Explicit option '{explicit_value}' not found")
            selected_text = explicit_value
        else:
            selected_el, selected_text = random.choice(candidates)

        driver.execute_script("arguments[0].scrollIntoView({block:'center'});", selected_el)
        try:
            selected_el.click()
        except:
            driver.execute_script("arguments[0].click();", selected_el)

        print(f"  ✅ Selected: {selected_text}")
        return selected_text

    except Exception as e:
        print(f"  ❌ Error selecting '{placeholder_text}': {e}")
        raise

# ----------------------------
# MAIN SCRIPT
# ----------------------------
try:
    # STEP 1: LOGIN
    print("\nSTEP 1: LOGIN")
    driver.get(LOGIN_URL)
    email_el = wait.until(EC.presence_of_element_located((By.NAME, "email")))
    email_el.send_keys(EMAIL)
    pwd_el = driver.find_element(By.NAME, "password")
    pwd_el.send_keys(PASSWORD)
    submit_btn = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
    submit_btn.click()
    print("✅ Logged in")
    wait.until(EC.presence_of_element_located((By.XPATH, "//*[contains(text(),'Dashboard')]")))
    time.sleep(0.5)

    # STEP 2: NAVIGATE TO CREATE PRODUCT
    print("\nSTEP 2: NAVIGATE TO CREATE PRODUCT PAGE")
    driver.get(CREATE_PRODUCT_URL)
    name_input = wait.until(EC.presence_of_element_located(
        (By.XPATH, "//input[@placeholder='Enter product name here (Ex. shirt)']")
    ))
    time.sleep(1)

    # STEP 3: ENTER PRODUCT NAME
    print("\nSTEP 3: ENTER PRODUCT NAME")
    product_name = "AutoProduct_" + str(random.randint(1000, 9999))
    name_input.send_keys(product_name)
    print(f"✅ Product name: {product_name}")

    # STEP 4: SELECT DROPDOWNS
    print("\nSTEP 4: SELECT CATEGORY, UNIT, BRAND")
    selected_category = click_and_select_by_placeholder(PLACEHOLDERS['category'])
    selected_unit = click_and_select_by_placeholder(PLACEHOLDERS['unit'])
    selected_brand = click_and_select_by_placeholder(PLACEHOLDERS['brand'])

    # STEP 5: CLICK NEXT
    print("\nSTEP 5: CLICK NEXT")
    next_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'Next')]")))
    driver.execute_script("arguments[0].scrollIntoView({block:'center'});", next_btn)
    time.sleep(0.2)
    try:
        next_btn.click()
    except:
        driver.execute_script("arguments[0].click();", next_btn)
    print("✅ Next clicked")
    time.sleep(1.2)

    # -------------------------------
    # STEP 6: SECOND PAGE - PURCHASE & SELLING PRICE
    # -------------------------------
    print("\nSTEP 6: ADD PURCHASE AND SELLING PRICE")

    purchase_input = wait.until(EC.presence_of_element_located(
        (By.XPATH, "//input[@placeholder='Purchase Price']")
    ))
    selling_input = wait.until(EC.presence_of_element_located(
        (By.XPATH, "//input[@placeholder='Selling Price']")
    ))

    # Realistic pricing based on product name
    product_lower = product_name.lower()
    if "shirt" in product_lower or "tshirt" in product_lower:
        purchase_price = random.randint(200, 500)
    elif "bag" in product_lower:
        purchase_price = random.randint(500, 1500)
    elif "phone" in product_lower or "electronics" in product_lower:
        purchase_price = random.randint(2000, 5000)
    else:
        purchase_price = random.randint(100, 1000)

    markup_percent = random.randint(20, 50)
    selling_price = int(purchase_price * (1 + markup_percent / 100))

    purchase_input.clear()
    purchase_input.send_keys(str(purchase_price))
    print(f"✅ Purchase Price: {purchase_price}")

    selling_input.clear()
    selling_input.send_keys(str(selling_price))
    print(f"✅ Selling Price: {selling_price}")

    # Click Update
    update_btn = wait.until(EC.element_to_be_clickable(
        (By.XPATH, "//button[contains(text(),'Update')]")
    ))
    driver.execute_script("arguments[0].scrollIntoView({block:'center'});", update_btn)
    time.sleep(0.2)
    try:
        update_btn.click()
    except:
        driver.execute_script("arguments[0].click();", update_btn)
    print("✅ Product updated successfully!")

except Exception as e:
    print("\n❌ ERROR OCCURRED")
    print(f"Error: {e}")
    traceback.print_exc()

finally:
    print("\nCLEANUP: closing browser")
    try:
        time.sleep(2)
        driver.quit()
    except:
        pass
