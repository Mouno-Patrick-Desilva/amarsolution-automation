from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import random
import time

# --- CONFIG ---
LOGIN_URL = "https://amarsolution.com/login"
EMAIL = "Tazbid"
PASSWORD = "Tazbid@2025"

# --- START DRIVER ---
driver = webdriver.Chrome()
driver.maximize_window()
wait = WebDriverWait(driver, 15)


def select_random_customer(driver, wait):
    """
    Opens the select2 dropdown and picks a random customer.
    """
    print("🔍 Attempting to select a random customer...")
    try:
        # 1. Open Dropdown (using JS to ensure it opens)
        # We use JS here because it matches your original approach which works for this specific element
        driver.execute_script("$('#contact_id').select2('open');")
        time.sleep(1)

        # 2. Wait for options to appear
        options = wait.until(EC.presence_of_all_elements_located(
            (By.CSS_SELECTOR, "li.select2-results__option[role='option']")
        ))

        # 3. Filter valid options (remove loading/empty ones)
        valid_options = [opt for opt in options if opt.text.strip() and "loading" not in opt.text.lower()]

        if not valid_options:
            raise Exception("No valid customers found in dropdown!")

        # 4. Pick Random
        random_customer = random.choice(valid_options)
        customer_name = random_customer.text

        # Scroll and Click
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", random_customer)
        random_customer.click()

        print(f"✅ Selected customer: {customer_name}")
        return True

    except Exception as e:
        print(f"❌ Error selecting customer: {e}")
        raise e


try:
    # --- 1. LOGIN ---
    driver.get(LOGIN_URL)
    print("🔐 Logging in...")
    wait.until(EC.presence_of_element_located((By.NAME, "email"))).send_keys(EMAIL)
    driver.find_element(By.NAME, "password").send_keys(PASSWORD)
    driver.find_element(By.CSS_SELECTOR, 'button[type="submit"]').click()
    print("✅ Login successful.")

    # # --- 2. NAVIGATE TO ORDER PAGE ---
    # wait.until(EC.element_to_be_clickable((By.LINK_TEXT, "Order"))).click()
    # print("🧾 Navigated to Order page.")
    # time.sleep(2)

    # # --- 2. NAVIGATE DIRECTLY TO ONLINE ORDER PAGE ---
    # driver.get("https://amarsolution.com/online-order")
    # print("🧾 Navigated to Online Order page directly.")
    # time.sleep(3)

    driver.get("https://amarsolution.com/online-order")

    WebDriverWait(driver, 15).until(
        EC.url_contains("/online-order")
    )

    WebDriverWait(driver, 15).until(
        EC.presence_of_element_located((By.ID, "search_product"))
    )

    print("🧾 Online Order page loaded successfully.")

    # --- 3. SELECT CUSTOMER ---
    select_random_customer(driver, wait)
    time.sleep(1.5)

    # --- 4. WAIT FOR PRODUCTS & ADD TO CART ---
    print("📦 Loading products...")
    products = wait.until(EC.presence_of_all_elements_located(
        (By.CSS_SELECTOR, ".product-list div, .col-md-2, .col-sm-3")
    ))

    if not products:
        raise Exception("No products found!")

    added = False
    attempts = 0

    # Try adding a product (retry logic for out-of-stock items)
    while not added and attempts < 12:
        products = driver.find_elements(By.CSS_SELECTOR, ".product-list div, .col-md-2, .col-sm-3")
        product = random.choice(products)

        try:
            driver.execute_script("arguments[0].scrollIntoView(true);", product)
            driver.execute_script("arguments[0].click();", product)
            time.sleep(0.8)
            attempts += 1

            # Check for "Are you sure?" (Out of stock popup)
            try:
                alert = WebDriverWait(driver, 1).until(
                    EC.visibility_of_element_located(
                        (By.XPATH, "//h2[contains(text(),'Are you sure?') or contains(.,'Are you sure')]")
                    )
                )
                print("⚠️ Product out of stock, retrying...")
                cancel_btn = driver.find_element(By.CSS_SELECTOR, "button.swal2-cancel, button.swal2-deny")
                driver.execute_script("arguments[0].click();", cancel_btn)
                time.sleep(0.5)
            except:
                # No alert means success
                added = True
                print("✅ Product added successfully.")

        except Exception as e:
            print("⚠️ Click failed, retrying...")
            attempts += 1
            time.sleep(0.5)

    if not added:
        raise Exception("Could not add product after multiple attempts.")

    # --- 5. CLICK PAYMENT ---
    payment_btn = wait.until(EC.element_to_be_clickable(
        (By.XPATH, "//button[contains(text(),'Payment') or contains(@class,'payment')]")
    ))
    driver.execute_script("arguments[0].click();", payment_btn)
    print("💳 Payment button clicked.")

    # --- 6. CLICK CHECKOUT ---
    checkout_btn = wait.until(EC.element_to_be_clickable(
        (By.XPATH, "//button[contains(text(),'Checkout') or contains(@class,'checkout')]")
    ))
    time.sleep(1)
    driver.execute_script("arguments[0].click();", checkout_btn)
    print("🎉 Checkout completed successfully!")

except Exception as e:
    print(f"❌ Script Error: {e}")

finally:
    print("⏳ Script finished. Closing in 5 seconds...")
    time.sleep(5)
    driver.quit()