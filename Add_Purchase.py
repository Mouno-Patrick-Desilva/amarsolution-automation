# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.chrome.options import Options
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
# import random
# import time
# import traceback
#
# # ---------------- CONFIG ---------------- #
# LOGIN_URL = "https://amarsolution.com/login"
# PRODUCTS_URL = "https://amarsolution.com/products"
# PURCHASE_URL = "https://amarsolution.com/purchase/create"
#
# EMAIL = "Tazbid"
# PASSWORD = "Tazbid@2025"
# QUANTITY_RANGE = (1, 10)
#
# # ---------------------------------------- #
# def wait_click(driver, locator, timeout=20):
#     return WebDriverWait(driver, timeout).until(
#         EC.element_to_be_clickable(locator)
#     )
#
# def wait_visible(driver, locator, timeout=20):
#     return WebDriverWait(driver, timeout).until(
#         EC.visibility_of_element_located(locator)
# )
#
# # ---------------- LOGIN ---------------- #
# def login(driver):
#     driver.get(LOGIN_URL)
#     print("🌐 Logging in...")
#
#     wait_visible(driver, (By.NAME, "email")).send_keys(EMAIL)
#     wait_visible(driver, (By.NAME, "password")).send_keys(PASSWORD)
#     wait_click(driver, (By.XPATH, "//button[contains(text(),'Log in')]")).click()
#
#     # Wait until dashboard is loaded
#     try:
#         WebDriverWait(driver, 30).until(
#             EC.presence_of_element_located((By.ID, "topbarLink3"))
#         )
#         print("✅ Dashboard loaded successfully!")
#     except:
#         print("❌ Dashboard did not load.")
#         driver.quit()
#         exit()
#
# # ---------------- GET RANDOM BARCODE ---------------- #
# def get_random_barcode(driver):
#     driver.get(PRODUCTS_URL)
#     print("📦 Loading Products List page...")
#     time.sleep(2)
#
#     # Wait for table to load
#     table = wait_visible(driver, (By.CSS_SELECTOR, "table#main-table"))
#
#     # Get all rows in tbody
#     rows = table.find_elements(By.CSS_SELECTOR, "tbody tr")
#     if not rows:
#         raise Exception("No products found in Products List.")
#
#     # Extract barcode from 4th column (index 3)
#     barcodes = []
#     for row in rows:
#         try:
#             cell = row.find_elements(By.TAG_NAME, "td")[3]  # 0-based index
#             barcode_text = cell.text.strip()
#             if barcode_text:
#                 barcodes.append(barcode_text)
#         except IndexError:
#             continue
#
#     if not barcodes:
#         raise Exception("No barcodes found in Products List.")
#
#     barcode = random.choice(barcodes)
#     print(f"🎯 Selected barcode: {barcode}")
#     return barcode
#
# # ---------------- ADD PURCHASE ---------------- #
# def add_purchase(driver, barcode):
#     driver.get(PURCHASE_URL)
#     print("🧾 Add Purchase page loaded...")
#     time.sleep(2)
#
#     # Paste barcode into search input
#     search_input = wait_visible(driver, (By.ID, "search_product"))
#     search_input.clear()
#     search_input.send_keys(barcode)
#     print(f"🔍 Barcode entered: {barcode}")
#     time.sleep(1.5)  # wait for autocomplete/load
#
#     # Optional: set quantity
#     try:
#         quantity_input = driver.find_element(By.CSS_SELECTOR, "input[name='quantity[]']")
#         qty = random.randint(*QUANTITY_RANGE)
#         quantity_input.clear()
#         quantity_input.send_keys(str(qty))
#         print(f"🔢 Quantity set: {qty}")
#     except:
#         print("⚠ Quantity input not found, skipping...")
#
#     # Get total amount
#     total_input = wait_visible(driver, (By.ID, "total"))
#     total_amount = total_input.get_attribute("value")
#     print(f"💲 Total amount: {total_amount}")
#
#     # Paste into paying amount
#     paying_input = wait_visible(driver, (By.CSS_SELECTOR, "input.paying_amount"))
#     paying_input.clear()
#     paying_input.send_keys(total_amount)
#     print(f"💵 Paying amount set: {total_amount}")
#
#     # Click Buy
#     buy_btn = wait_click(driver, (By.ID, "savePurchase"))
#     buy_btn.click()
#     print("🛒 Buy button clicked. Waiting for confirmation...")
#
#     # --- Handle SweetAlert confirmation ---
#     try:
#         yes_btn = WebDriverWait(driver, 10).until(
#             EC.element_to_be_clickable((By.CSS_SELECTOR, "button.swal2-confirm"))
#         )
#         yes_btn.click()
#         print("✅ Confirmed purchase via SweetAlert!")
#     except:
#         print("⚠ SweetAlert confirmation not found or already handled.")
#
#     time.sleep(1)
#     print("🎉 Purchase completed!\n")
#
# # ---------------- MAIN ---------------- #
# def main():
#     chrome_options = Options()
#     chrome_options.add_argument("--start-maximized")
#     driver = webdriver.Chrome(options=chrome_options)
#
#     try:
#         login(driver)
#
#         # Purchase only 1 product
#         barcode = get_random_barcode(driver)
#         add_purchase(driver, barcode)
#
#     except Exception as e:
#         print("\n❌ ERROR OCCURRED:")
#         traceback.print_exc()
#
#     finally:
#         time.sleep(3)
#         driver.quit()
#
# if __name__ == "__main__":
#     main()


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
QUANTITY_RANGE = (1, 10)  # min and max quantity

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

    # Wait until dashboard is loaded
    try:
        WebDriverWait(driver, 30).until(
            EC.presence_of_element_located((By.ID, "topbarLink3"))
        )
        print("✅ Dashboard loaded successfully!")
    except:
        print("❌ Dashboard did not load.")
        driver.quit()
        exit()

# ---------------- GET RANDOM BARCODE ---------------- #
def get_random_barcode(driver):
    driver.get(PRODUCTS_URL)
    print("📦 Loading Products List page...")
    time.sleep(2)

    # Wait for table to load
    table = wait_visible(driver, (By.CSS_SELECTOR, "table#main-table"))

    # Get all rows in tbody
    rows = table.find_elements(By.CSS_SELECTOR, "tbody tr")
    if not rows:
        raise Exception("No products found in Products List.")

    # Extract barcode from 4th column (index 3)
    barcodes = []
    for row in rows:
        try:
            cell = row.find_elements(By.TAG_NAME, "td")[3]  # 0-based index
            barcode_text = cell.text.strip()
            if barcode_text:
                barcodes.append(barcode_text)
        except IndexError:
            continue

    if not barcodes:
        raise Exception("No barcodes found in Products List.")

    barcode = random.choice(barcodes)
    print(f"🎯 Selected barcode: {barcode}")
    return barcode

# ---------------- CHANGE QUANTITY ---------------- #
def change_quantity(driver, product_id, desired_quantity):
    """
    Sets the product quantity by clicking plus/minus buttons until desired quantity.
    Assumes default quantity is 1.
    """
    for _ in range(desired_quantity - 1):  # start from 1
        try:
            plus_btn = driver.find_element(
                By.XPATH,
                f"//button[contains(@onclick, 'purchasequantityIncrement({product_id})')]"
            )
            plus_btn.click()
            time.sleep(0.3)
        except:
            print(f"⚠ Could not increase quantity for product {product_id}")
            break
    print(f"🔢 Quantity set to {desired_quantity} for product {product_id}")

# ---------------- ADD PURCHASE ---------------- #
def add_purchase(driver, barcode):
    driver.get(PURCHASE_URL)
    print("🧾 Add Purchase page loaded...")
    time.sleep(2)

    # Paste barcode into search input
    search_input = wait_visible(driver, (By.ID, "search_product"))
    search_input.clear()
    search_input.send_keys(barcode)
    print(f"🔍 Barcode entered: {barcode}")
    time.sleep(1.5)  # wait for autocomplete/load

    # Optional: get product_id for quantity buttons
    try:
        product_row = driver.find_element(
            By.XPATH, f"//tr[td[contains(text(),'{barcode}')]]"
        )
        product_id = product_row.get_attribute("data-product-id")
        if not product_id:
            # fallback: parse from increment button onclick
            btn = product_row.find_element(By.CSS_SELECTOR, "button.quantity-right-plus")
            onclick_text = btn.get_attribute("onclick")  # e.g., purchasequantityIncrement(942207)
            product_id = onclick_text.split("(")[1].split(")")[0]
    except:
        print("⚠ Could not find product_id for quantity buttons, defaulting to first plus button")
        btn = driver.find_element(By.CSS_SELECTOR, "button.quantity-right-plus")
        onclick_text = btn.get_attribute("onclick")
        product_id = onclick_text.split("(")[1].split(")")[0]

    # Set random quantity by clicking plus buttons
    desired_qty = random.randint(*QUANTITY_RANGE)
    change_quantity(driver, product_id, desired_qty)

    # Get total amount
    total_input = wait_visible(driver, (By.ID, "total"))
    total_amount = total_input.get_attribute("value")
    print(f"💲 Total amount: {total_amount}")

    # Paste into paying amount
    paying_input = wait_visible(driver, (By.CSS_SELECTOR, "input.paying_amount"))
    paying_input.clear()
    paying_input.send_keys(total_amount)
    print(f"💵 Paying amount set: {total_amount}")

    # Click Buy
    buy_btn = wait_click(driver, (By.ID, "savePurchase"))
    buy_btn.click()
    print("🛒 Buy button clicked. Waiting for confirmation...")

    # --- Handle SweetAlert confirmation ---
    try:
        yes_btn = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "button.swal2-confirm"))
        )
        yes_btn.click()
        print("✅ Confirmed purchase via SweetAlert!")
    except:
        print("⚠ SweetAlert confirmation not found or already handled.")

    time.sleep(1)
    print("🎉 Purchase completed!\n")

# ---------------- MAIN ---------------- #
def main():
    chrome_options = Options()
    chrome_options.add_argument("--start-maximized")
    driver = webdriver.Chrome(options=chrome_options)

    try:
        login(driver)

        # Purchase only 1 product
        barcode = get_random_barcode(driver)
        add_purchase(driver, barcode)

    except Exception as e:
        print("\n❌ ERROR OCCURRED:")
        traceback.print_exc()

    finally:
        time.sleep(3)
        driver.quit()

if __name__ == "__main__":
    main()

