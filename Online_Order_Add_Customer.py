from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from faker import Faker
import random
import time

fake = Faker()

# --- CONFIG ---
LOGIN_URL = "https://amarsolution.com/login"
EMAIL = "Tazbid"
PASSWORD = "Tazbid@2025"

# Values you provided
SELECTED_COUNTRY = "Bangladesh"
SELECTED_GROUP = "Retail"

# --- START DRIVER ---
driver = webdriver.Chrome()
driver.maximize_window()
wait = WebDriverWait(driver, 15)

def choose_from_chosen(driver, select_id, value_text, timeout=10):
    """
    Generic helper to select a visible option from a Chosen jQuery dropdown.
    - select_id: the original <select> id (e.g., "country" or "customer_group_id")
    - value_text: exact or partial visible text to match (e.g., "Bangladesh")
    """
    chosen_id = f"{select_id}_chosen"
    # Wait for chosen container to exist and be clickable
    chosen = WebDriverWait(driver, timeout).until(
        EC.element_to_be_clickable((By.ID, chosen_id))
    )
    driver.execute_script("arguments[0].scrollIntoView(true);", chosen)
    driver.execute_script("arguments[0].click();", chosen)

    # Try to type into search input if present (speeds up filtering)
    try:
        search_input = WebDriverWait(driver, 1).until(
            EC.presence_of_element_located((By.XPATH, f"//div[@id='{chosen_id}']//div[contains(@class,'chosen-search')]/input"))
        )
        search_input.clear()
        search_input.send_keys(value_text)
        time.sleep(0.2)
    except:
        # no search input — that's fine
        pass

    # Wait for the matching li to appear and click it
    option_xpath = f"//div[@id='{chosen_id}']//ul[contains(@class,'chosen-results')]/li[contains(normalize-space(.), '{value_text}')]"
    opt = WebDriverWait(driver, timeout).until(EC.element_to_be_clickable((By.XPATH, option_xpath)))
    driver.execute_script("arguments[0].click();", opt)
    time.sleep(0.2)  # short pause to let chosen finalize selection

try:
    # --- LOGIN ---
    driver.get(LOGIN_URL)
    wait.until(EC.presence_of_element_located((By.NAME, "email"))).send_keys(EMAIL)
    driver.find_element(By.NAME, "password").send_keys(PASSWORD)
    driver.find_element(By.CSS_SELECTOR, 'button[type="submit"]').click()
    print("✅ Logged in successfully!")

    # --- NAVIGATE TO ORDER PAGE ---
    wait.until(EC.element_to_be_clickable((By.LINK_TEXT, "Order"))).click()
    print("🧾 Navigated to Order page.")

    # --- CLICK ADD NEW CUSTOMER BUTTON ---
    add_customer_btn = wait.until(EC.element_to_be_clickable((By.ID, "addNewCustomer")))
    driver.execute_script("arguments[0].click();", add_customer_btn)
    print("🧍‍♂️ Add New Customer button clicked.")

    # --- WAIT FOR MODAL POST-OPEN RENDER ---
    wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, ".modal.show")))
    # extra short wait for JS-rendered inputs
    time.sleep(0.4)

    # --- FILL CUSTOMER FORM ---
    # NAME
    name_field = wait.until(EC.presence_of_element_located((By.NAME, "name")))
    name = fake.name()
    name_field.clear()
    name_field.send_keys(name)

    # MOBILE (input with id="mobile" and name="mobile" in the form)
    phone = "01" + "".join([str(random.randint(0, 9)) for _ in range(9)])
    mobile_field = wait.until(EC.presence_of_element_located((By.ID, "mobile")))
    mobile_field.clear()
    mobile_field.send_keys(phone)

    # ADDRESS
    address_field = wait.until(EC.presence_of_element_located((By.NAME, "address")))
    address = fake.address().split("\n")[0]
    address_field.clear()
    address_field.send_keys(address)

    print(f"🆕 Creating new customer: {name} | {phone} | {address}")

    # # --- SELECT COUNTRY (Chosen dropdown) ---
    # # original <select id="country"> exists but is display:none; the visible chosen UI id is "country_chosen"
    # choose_from_chosen(driver, "country", SELECTED_COUNTRY)
    # print(f"🌍 Country set to: {SELECTED_COUNTRY}")

    # # --- SELECT CUSTOMER GROUP (Chosen dropdown) ---
    # # original select id is "customer_group_id"
    # # If your actual id differs, change "customer_group_id" accordingly.
    # choose_from_chosen(driver, "customer_group_id", SELECTED_GROUP)
    # print(f"👥 Customer group set to: {SELECTED_GROUP}")

    # --- SAVE CUSTOMER ---
    # In your HTML the Save button has id="submit"
    submit_btn = wait.until(EC.element_to_be_clickable((By.ID, "submit")))
    driver.execute_script("arguments[0].click();", submit_btn)
    print("💾 Customer saved successfully!")

    time.sleep(10)

    # Wait until modal disappears and customer is set (you may need to adjust selector if app shows a toast)
    WebDriverWait(driver, 10).until(EC.invisibility_of_element_located((By.CSS_SELECTOR, ".modal.show")))
    time.sleep(0.6)  # allow UI to update

    # --- WAIT FOR PRODUCTS TO LOAD ---
    products = wait.until(
        EC.presence_of_all_elements_located(
            (By.CSS_SELECTOR, ".product-list div, .col-md-2, .col-sm-3")
        )
    )
    if not products:
        raise Exception("No products found!")

    # --- TRY PRODUCTS UNTIL SUCCESSFUL ADD ---
    added = False
    attempts = 0
    while not added and attempts < 12:
        product = random.choice(products)
        try:
            driver.execute_script("arguments[0].scrollIntoView(true);", product)
            driver.execute_script("arguments[0].click();", product)
            time.sleep(0.8)
            attempts += 1

            # Check if "Are you sure?" popup appears (out of stock)
            try:
                alert = WebDriverWait(driver, 1.5).until(
                    EC.visibility_of_element_located((By.XPATH, "//h2[contains(text(),'Are you sure?') or contains(.,'Are you sure')]"))
                )
                print("⚠️ Product likely out of stock, cancelling...")
                cancel_btn = driver.find_element(By.CSS_SELECTOR, "button.swal2-cancel, button.swal2-deny")
                driver.execute_script("arguments[0].click();", cancel_btn)
                time.sleep(0.5)
            except:
                # No alert = product added successfully
                added = True
                print("✅ Product added successfully.")
        except Exception as e:
            # product click might fail if stale or not interactable -> refresh product list and retry
            print("⚠️ Product click issue, retrying...", str(e))
            products = driver.find_elements(By.CSS_SELECTOR, ".product-list div, .col-md-2, .col-sm-3")
            attempts += 1
            time.sleep(0.5)

    if not added:
        raise Exception("Could not find an in-stock product after several tries.")

    # --- CLICK PAYMENT BUTTON ---
    payment_btn = wait.until(
        EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'Payment') or contains(@class,'payment')]"))
    )
    driver.execute_script("arguments[0].click();", payment_btn)
    print("💳 Payment button clicked.")

    # --- CLICK CHECKOUT ---
    checkout_btn = wait.until(
        EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'Checkout') or contains(@class,'checkout')]"))
    )
    time.sleep(0.5)
    driver.execute_script("arguments[0].click();", checkout_btn)
    print("🎉 Checkout completed successfully!")

except Exception as e:
    print(f"❌ Error: {e}")

finally:
    time.sleep(4)
    driver.quit()