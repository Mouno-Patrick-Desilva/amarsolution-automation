from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import random
import time
import traceback

# ---------------- CONFIG ---------------- #
LOGIN_URL = "https://amarsolution.com/login"
PRODUCTS_URL = "https://amarsolution.com/products"
PURCHASE_URL = "https://amarsolution.com/purchase/create"

EMAIL = "Tazbid"
PASSWORD = "Tazbid@2025"
QUANTITY_RANGE = (1, 5)      # quantity per product
PRODUCT_COUNT_RANGE = (2, 3) # number of products per purchase

# ---------------------------------------- #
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

# ---------------- GET MULTIPLE BARCODES ---------------- #
def get_multiple_barcodes(driver, count):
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

    if len(barcodes) < count:
        raise Exception("Not enough products found")

    selected = random.sample(barcodes, count)
    print(f"🎯 Selected barcodes: {selected}")
    return selected

# ---------------- CHANGE QUANTITY ---------------- #
def change_quantity(driver, product_id, desired_quantity):
    for _ in range(desired_quantity - 1):
        try:
            plus_btn = driver.find_element(
                By.XPATH,
                f"//button[contains(@onclick,'purchasequantityIncrement({product_id})')]"
            )
            plus_btn.click()
            time.sleep(0.3)
        except:
            break
    print(f"🔢 Quantity set to {desired_quantity}")

# ---------------- SAFE RANDOM SELECT2 ---------------- #
def select_random_select2(driver, container_id, exclude_text="guest"):
    box = wait_click(driver, (By.ID, container_id))
    box.click()
    time.sleep(1)

    WebDriverWait(driver, 10).until(
        EC.presence_of_all_elements_located((By.CSS_SELECTOR, "li.select2-results__option"))
    )

    while True:
        options = [
            opt for opt in driver.find_elements(By.CSS_SELECTOR, "li.select2-results__option")
            if opt.text.strip() and exclude_text.lower() not in opt.text.lower()
        ]

        if not options:
            raise Exception("No valid Select2 options found")

        chosen = random.choice(options)
        try:
            chosen_text = chosen.text
            chosen.click()
            break
        except:
            time.sleep(0.5)

    print(f"✔ Selected: {chosen_text}")

# ---------------- ADD PURCHASE ---------------- #
def add_purchase(driver, barcodes):
    driver.get(PURCHASE_URL)
    print("🧾 Purchase page opened")
    time.sleep(2)

    # ✅ Click search_product first (before customer)
    search_input = wait_click(driver, (By.ID, "search_product"))

    # Add multiple products
    for barcode in barcodes:
        search_input.clear()
        search_input.send_keys(barcode)
        print(f"🔍 Added product: {barcode}")
        time.sleep(1.5)  # wait for autocomplete to load

        try:
            row = driver.find_element(
                By.XPATH, f"//tr[td[contains(text(),'{barcode}')]]"
            )
            btn = row.find_element(By.CSS_SELECTOR, "button.quantity-right-plus")
        except:
            btn = driver.find_element(By.CSS_SELECTOR, "button.quantity-right-plus")

        onclick = btn.get_attribute("onclick")
        product_id = onclick.split("(")[1].split(")")[0]

        qty = random.randint(*QUANTITY_RANGE)
        change_quantity(driver, product_id, qty)

    # ✅ Select random customer at the end
    select_random_select2(driver, "select2-contact_id-container")

    # Pay full amount
    total = wait_visible(driver, (By.ID, "total")).get_attribute("value")
    paying = wait_visible(driver, (By.CSS_SELECTOR, "input.paying_amount"))
    paying.clear()
    paying.send_keys(total)
    print(f"💵 Paying total: {total}")

    # Click Buy
    wait_click(driver, (By.ID, "savePurchase")).click()
    print("🛒 Buy clicked")

    try:
        wait_click(driver, (By.CSS_SELECTOR, "button.swal2-confirm"), 10).click()
        print("✅ Purchase confirmed")
    except:
        print("⚠ Confirmation not found")

# ---------------- MAIN ---------------- #
def main():
    options = Options()
    options.add_argument("--start-maximized")
    driver = webdriver.Chrome(options=options)

    try:
        login(driver)

        product_count = random.randint(*PRODUCT_COUNT_RANGE)
        barcodes = get_multiple_barcodes(driver, product_count)

        add_purchase(driver, barcodes)

    except Exception:
        print("❌ ERROR")
        traceback.print_exc()

    finally:
        time.sleep(3)
        driver.quit()

if __name__ == "__main__":
    main()
