# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
# import random
# import time
#
# # --- CONFIG ---
# LOGIN_URL = "https://amarsolution.com/login"
# EMAIL = "Tazbid"
# PASSWORD = "Tazbid@2025"
#
# # --- START DRIVER ---
# driver = webdriver.Chrome()
# driver.maximize_window()
# wait = WebDriverWait(driver, 15)
#
# try:
#     # --- LOGIN ---
#     driver.get(LOGIN_URL)
#     wait.until(EC.presence_of_element_located((By.NAME, "email"))).send_keys(EMAIL)
#     driver.find_element(By.NAME, "password").send_keys(PASSWORD)
#     driver.find_element(By.CSS_SELECTOR, 'button[type="submit"]').click()
#     print("✅ Logged in successfully!")
#
#     # # --- WAIT FOR DASHBOARD TO LOAD ---
#     # wait.until(EC.url_contains("dashboard"))
#     # print("🏠 Dashboard loaded successfully.")
#
#     # NAVIGATE TO Sales  POS
#     WebDriverWait(driver, 2).until(
#         EC.element_to_be_clickable((By.LINK_TEXT, "Sales"))
#     ).click()
#
#     # CLICK  POS LINK
#     WebDriverWait(driver, 2).until(
#         EC.element_to_be_clickable((By.LINK_TEXT, "POS"))
#     ).click()
#
#     # --- WAIT FOR POS PAGE TO LOAD ---
#     wait.until(
#         EC.presence_of_element_located(
#             (By.CSS_SELECTOR, "input[placeholder*='Product Name']")
#         )
#     )
#     print("✅ POS panel loaded successfully.")
#
#     # --- SELECT GUEST CUSTOMER ---
#     print("🧾 Selecting Guest customer...")
#     try:
#         guest_customer = wait.until(
#             EC.element_to_be_clickable(
#                 (
#                     By.XPATH,
#                     "//button[contains(text(),'Guest')] | //option[contains(text(),'Guest')] | //span[contains(text(),'Guest')]",
#                 )
#             )
#         )
#         driver.execute_script("arguments[0].click();", guest_customer)
#         print("✅ Guest Customer selected.")
#     except:
#         print("⚠️ Could not find Guest Customer button. Skipping...")
#
#     # --- RANDOM PRODUCT SELECTION ---
#     print("🛒 Selecting a random product...")
#     products = wait.until(
#         EC.presence_of_all_elements_located(
#             (By.CSS_SELECTOR, ".product-list div, .col-md-2, .col-sm-3")
#         )
#     )
#
#     if not products:
#         raise Exception("No products found on POS page.")
#
#     random_product = random.choice(products)
#     driver.execute_script("arguments[0].scrollIntoView(true);", random_product)
#     driver.execute_script("arguments[0].click();", random_product)
#     print("✅ Random product added to cart.")
#
#     # --- CLICK PAYMENT BUTTON ---
#     print("💳 Proceeding to payment...")
#     payment_btn = wait.until(
#         EC.element_to_be_clickable(
#             (By.XPATH, "//button[contains(text(),'Payment') or contains(@class,'payment')]")
#         )
#     )
#     driver.execute_script("arguments[0].click();", payment_btn)
#     print("✅ Payment button clicked.")
#
#     # --- WAIT FOR CHECKOUT PANEL ---
#     print("⌛ Waiting for Checkout panel...")
#     checkout_btn = wait.until(
#         EC.element_to_be_clickable(
#             (By.XPATH, "//button[contains(text(),'Checkout') or contains(@class,'checkout')]")
#         )
#     )
#
#     # --- CLICK CHECKOUT ---
#     time.sleep(1)
#     driver.execute_script("arguments[0].click();", checkout_btn)
#     print("🎉 Checkout completed successfully!")
#
# except Exception as e:
#     print(f"❌ Error: {e}")
#
# finally:
#     time.sleep(5)
#     driver.quit()


from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import StaleElementReferenceException
import random
import time

# --- CONFIG ---
LOGIN_URL = "https://amarsolution.com/login"
EMAIL = "Tazbid"
PASSWORD = "Tazbid@2025"
PRODUCT_CLICKS = 5   # how many products to add

# --- START DRIVER ---
driver = webdriver.Chrome()
driver.maximize_window()
wait = WebDriverWait(driver, 20)

try:
    # --- LOGIN ---
    driver.get(LOGIN_URL)
    wait.until(EC.presence_of_element_located((By.NAME, "email"))).send_keys(EMAIL)
    driver.find_element(By.NAME, "password").send_keys(PASSWORD)
    driver.find_element(By.CSS_SELECTOR, 'button[type="submit"]').click()
    print("✅ Logged in successfully!")

    # --- NAVIGATE TO POS ---
    wait.until(EC.element_to_be_clickable((By.LINK_TEXT, "Sales"))).click()
    wait.until(EC.element_to_be_clickable((By.LINK_TEXT, "POS"))).click()

    # --- WAIT FOR POS PANEL ---
    wait.until(
        EC.presence_of_element_located(
            (By.CSS_SELECTOR, "input[placeholder*='Product Name']")
        )
    )
    print("✅ POS panel loaded successfully.")

    # --- SELECT GUEST CUSTOMER ---
    print("🧾 Selecting Guest customer...")
    try:
        guest_customer = wait.until(
            EC.element_to_be_clickable(
                (
                    By.XPATH,
                    "//button[contains(text(),'Guest')] | //option[contains(text(),'Guest')] | //span[contains(text(),'Guest')]",
                )
            )
        )
        driver.execute_script("arguments[0].click();", guest_customer)
        print("✅ Guest Customer selected.")
    except:
        print("⚠️ Guest Customer not found. Skipping...")

    # --- ADD MULTIPLE RANDOM PRODUCTS ---
    print("🛒 Adding products to cart...")

    for i in range(PRODUCT_CLICKS):
        try:
            print(f"➡ Product attempt {i + 1}")

            # Re-fetch product cards every loop (DOM refresh fix)
            products = wait.until(
                EC.presence_of_all_elements_located(
                    (By.CSS_SELECTOR, ".card.text-center")
                )
            )

            if not products:
                raise Exception("No product cards found.")

            product = random.choice(products)

            driver.execute_script(
                "arguments[0].scrollIntoView({block:'center'});", product
            )
            time.sleep(0.3)

            driver.execute_script("arguments[0].click();", product)
            print("✅ Product added")

            time.sleep(1)  # allow cart update

        except StaleElementReferenceException:
            print("🔄 DOM refreshed, retrying...")
            time.sleep(0.5)
            continue

    # --- CLICK PAYMENT BUTTON ---
    print("💳 Proceeding to payment...")
    payment_btn = wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, "//button[contains(text(),'Payment') or contains(@class,'payment')]")
        )
    )
    driver.execute_script("arguments[0].click();", payment_btn)
    print("✅ Payment button clicked.")

    # --- CLICK CHECKOUT ---
    print("⌛ Waiting for Checkout panel...")
    checkout_btn = wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, "//button[contains(text(),'Checkout') or contains(@class,'checkout')]")
        )
    )

    time.sleep(1)
    driver.execute_script("arguments[0].click();", checkout_btn)
    print("🎉 Checkout completed successfully!")

except Exception as e:
    print(f"❌ Script Error: {e}")

finally:
    time.sleep(5)
    driver.quit()

