from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import random
import time
import traceback
import re

# ---------------- CONFIG ---------------- #
LOGIN_URL = "https://amarsolution.com/login"
PRODUCTS_URL = "https://amarsolution.com/products"
QUOTATION_URL = "https://amarsolution.com/quotation/create"

EMAIL = "Tazbid"
PASSWORD = "Tazbid@2025"

PRODUCT_COUNT_RANGE = (2, 3)
QUANTITY_RANGE = (1, 5)
DISCOUNT_AMOUNT_RANGE = (20, 200)
DISCOUNT_PERCENT_RANGE = (5, 20)

# --------------------------------------- #
def wait_click(driver, locator, timeout=20):
    return WebDriverWait(driver, timeout).until(
        EC.element_to_be_clickable(locator)
    )

def wait_visible(driver, locator, timeout=20):
    return WebDriverWait(driver, timeout).until(
        EC.visibility_of_element_located(locator)
    )

# ---------------- LOGIN ---------------- #
def login(driver):
    driver.get(LOGIN_URL)
    print("🌐 Logging in...")

    wait_visible(driver, (By.NAME, "email")).send_keys(EMAIL)
    wait_visible(driver, (By.NAME, "password")).send_keys(PASSWORD)
    wait_click(driver, (By.XPATH, "//button[contains(text(),'Log in')]")).click()

    WebDriverWait(driver, 30).until(
        EC.presence_of_element_located((By.ID, "topbarLink3"))
    )
    print("✅ Login successful")

# ---------------- GET RANDOM BARCODES ---------------- #
def get_random_barcodes(driver, count):
    driver.get(PRODUCTS_URL)
    print("📦 Loading products...")
    time.sleep(2)

    table = wait_visible(driver, (By.CSS_SELECTOR, "table#main-table"))
    rows = table.find_elements(By.CSS_SELECTOR, "tbody tr")

    barcodes = []
    for row in rows:
        try:
            barcode = row.find_elements(By.TAG_NAME, "td")[3].text.strip()
            if barcode:
                barcodes.append(barcode)
        except:
            pass

    selected = random.sample(barcodes, count)
    print(f"🎯 Selected barcodes: {selected}")
    return selected

# ---------------- CHANGE QUANTITY ---------------- #
# def change_quantity(driver, product_id, qty):
#     for _ in range(qty - 1):
#         try:
#             btn = driver.find_element(
#                 By.XPATH,
#                 f"//button[contains(@onclick,'quantityIncrement({product_id})') or contains(@onclick,'quotationquantityIncrement({product_id})')]"
#             )
#             btn.click()
#             time.sleep(0.3)
#         except:
#             break
#     print(f"🔢 Quantity set to {qty}")

def change_quantity(driver, product_id, qty):
    for _ in range(qty - 1):
        btn = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable(
                (By.XPATH, f"//button[contains(@onclick,'qtyIncrement({product_id})')]")
            )
        )
        driver.execute_script("arguments[0].click();", btn)
        time.sleep(0.3)

    print(f"🔢 Quantity set to {qty}")


# ---------------- SAFE SELECT2 ---------------- #
def select_random_customer(driver):
    wait_click(driver, (By.ID, "select2-contact_id-container")).click()
    time.sleep(1)

    WebDriverWait(driver, 10).until(
        EC.presence_of_all_elements_located(
            (By.CSS_SELECTOR, "li.select2-results__option")
        )
    )

    options = [
        opt for opt in driver.find_elements(
            By.CSS_SELECTOR, "li.select2-results__option"
        )
        if opt.text.strip() and "select" not in opt.text.lower()
    ]

    chosen = random.choice(options)
    chosen_text = chosen.text
    chosen.click()
    print(f"✔ Customer selected: {chosen_text}")

# ---------------- ADD QUOTATION ---------------- #
def add_quotation(driver, barcodes):
    driver.get(QUOTATION_URL)
    print("🧾 Quotation page opened")
    time.sleep(2)

    search = wait_click(driver, (By.ID, "search_product"))

    # Add products
    for barcode in barcodes:
        search.clear()
        search.send_keys(barcode)
        print(f"🔍 Product added: {barcode}")
        time.sleep(1.5)

        try:
            row = driver.find_element(
                By.XPATH, f"//tr[td[contains(text(),'{barcode}')]]"
            )
            btn = row.find_element(By.CSS_SELECTOR, "button.quantity-right-plus")
        except:
            btn = driver.find_element(By.CSS_SELECTOR, "button.quantity-right-plus")


        onclick = btn.get_attribute("onclick")
        product_id = re.search(r'qtyIncrement\((\d+)\)', onclick).group(1)

        qty = random.randint(*QUANTITY_RANGE)
        change_quantity(driver, product_id, qty)

    # Select customer AFTER products
    select_random_customer(driver)

    # Apply random discount
    discount_input = wait_visible(driver, (By.ID, "discountAmountOrPercentage"))

    if random.choice([True, False]):
        discount = f"{random.randint(*DISCOUNT_PERCENT_RANGE)}%"
    else:
        discount = str(random.randint(*DISCOUNT_AMOUNT_RANGE))

    discount_input.clear()
    discount_input.send_keys(discount)
    print(f"🏷 Discount applied: {discount}")

    # SCROLL + SAVE
    save_btn = wait_visible(driver, (By.CSS_SELECTOR, "button.submit-btn-action"))
    driver.execute_script(
        "arguments[0].scrollIntoView({behavior:'smooth', block:'center'});",
        save_btn
    )
    time.sleep(1)
    save_btn.click()
    print("💾 Quotation saved successfully")

# ---------------- MAIN ---------------- #
def main():
    options = Options()
    options.add_argument("--start-maximized")
    driver = webdriver.Chrome(options=options)

    try:
        login(driver)

        product_count = random.randint(*PRODUCT_COUNT_RANGE)
        barcodes = get_random_barcodes(driver, product_count)

        add_quotation(driver, barcodes)

    except Exception:
        print("❌ ERROR")
        traceback.print_exc()

    finally:
        time.sleep(4)
        driver.quit()





if __name__ == "__main__":
    main()
