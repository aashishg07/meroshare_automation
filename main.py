import os
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC
from dotenv import load_dotenv

load_dotenv()

# USERNAME = os.getenv("USERNAME")
USERNAME = "01800929"
PASSWORD = os.getenv("PASSWORD")
BANK_NAME = os.getenv("BANK_NAME")  # e.g. "NIC Asia Bank Limited"
COMPANY_NAME = os.getenv("COMPANY_NAME")

BANK = os.getenv("FORM_BANK")  # Bank value (option value)
BRANCH = os.getenv("FORM_BRANCH")
APPLIED_KITTA = os.getenv("FORM_APPLIED_KITTA")
CRN = os.getenv("FORM_CRN")
ACCOUNT_NUMBER = os.getenv("FORM_ACCOUNT_NUMBER")
TRANSACTION_PIN = os.getenv("TRANSACTION_PIN") 


driver = webdriver.Chrome()
driver.get("https://meroshare.cdsc.com.np/#/login")

wait = WebDriverWait(driver, 20)

# Username
username_input = wait.until(
    EC.visibility_of_element_located((By.ID, "username"))
)
driver.execute_script("arguments[0].value = arguments[1]; arguments[0].dispatchEvent(new Event('input'))", username_input, USERNAME)

# Password
password_input = wait.until(
    EC.visibility_of_element_located((By.ID, "password"))
)
driver.execute_script("arguments[0].value = arguments[1]; arguments[0].dispatchEvent(new Event('input'))", password_input, PASSWORD)

# Bank/DP via Select2
select2_box = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, ".select2-selection")))
select2_box.click()

search_box = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, ".select2-search__field")))
search_box.send_keys(BANK_NAME)
search_box.send_keys(u'\ue007')  # Press Enter

# Click Login
login_button = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "button[type='submit']")))
login_button.click()


wait = WebDriverWait(driver, 10)

my_asba_link = wait.until(
    EC.element_to_be_clickable((By.LINK_TEXT, "My ASBA"))
)

# click it
my_asba_link.click()


wait = WebDriverWait(driver, 15)

# Wait until the company list is loaded
company_div = wait.until(
    EC.presence_of_element_located(
        (By.XPATH, f"//div[contains(@class, 'company-list') and .//span[contains(text(), '{COMPANY_NAME}')]]")
    )
)

# Find the Apply button inside that company div
apply_button = company_div.find_element(By.CSS_SELECTOR, "button.btn-issue")

# Click the Apply button
apply_button.click()


wait = WebDriverWait(driver, 15)

# --- Select Bank ---
bank_option = wait.until(
    EC.element_to_be_clickable(
        (By.XPATH, f"//select[@id='selectBank']/option[text()='{BANK_NAME}']")
    )
)
bank_option.click()


time.sleep(1)
# Wait until the account dropdown is populated after bank selection
account_select = wait.until(
    EC.presence_of_element_located((By.ID, "accountNumber"))
)

# Wait until the options inside the select element are > 1 (ignoring the placeholder)
wait.until(lambda driver: len(account_select.find_elements(By.TAG_NAME, "option")) > 1)

# Now select the account number from env
Select(account_select).select_by_value(ACCOUNT_NUMBER)


# --- Fill Applied Kitta ---
kitta_input = wait.until(
    EC.visibility_of_element_located((By.ID, "appliedKitta"))
)
kitta_input.clear()
kitta_input.send_keys(APPLIED_KITTA)

# --- Fill CRN ---
crn_input = wait.until(
    EC.visibility_of_element_located((By.ID, "crnNumber"))
)
crn_input.clear()
crn_input.send_keys(CRN)

# --- Tick Disclaimer ---
disclaimer_checkbox = wait.until(
    EC.element_to_be_clickable((By.ID, "disclaimer"))
)
if not disclaimer_checkbox.is_selected():
    disclaimer_checkbox.click()
    
    
# Wait until the Proceed button is clickable
proceed_button = wait.until(
    EC.element_to_be_clickable((By.XPATH, "//button[span[text()='Proceed']]"))
)

# Click the Proceed button
proceed_button.click()


# Wait for the transaction PIN input to be visible
pin_input = WebDriverWait(driver, 1).until(
    EC.presence_of_element_located((By.ID, "transactionPIN"))
)
pin_input.clear()
pin_input.send_keys(TRANSACTION_PIN)


# # small delay to let Angular update the button
# time.sleep(0.5)

# # 2️⃣ Locate Apply button AFTER PIN is entered
# apply_button = driver.find_element(By.XPATH, "//div[contains(@class,'confirm-page-btn')]//button[span[text()='Apply']]")

# print("Outer HTML:", apply_button.get_attribute("outerHTML"))
# print("Enabled:", apply_button.is_enabled())
# print("Displayed:", apply_button.is_displayed())
# print("Classes:", apply_button.get_attribute("class"))


# print("Button enabled:", apply_button.is_enabled())
# print("Button displayed:", apply_button.is_displayed())

# # 3️⃣ Scroll into view and click using JS
# driver.execute_script("arguments[0].scrollIntoView(true);", apply_button)
# time.sleep(0.2)
# driver.execute_script("arguments[0].click();", apply_button)

# # 4️⃣ Wait for error message to confirm if PIN is wrong
# try:
#     error_message = WebDriverWait(driver, 5).until(
#         EC.presence_of_element_located(
#             (By.XPATH, "//div[contains(@class,'transaction-pin-block')]//i[@tooltip]")
#         )
#     )
#     print("Wrong PIN:", error_message.get_attribute("tooltip"))
# except:
#     print("Apply clicked successfully or no error appeared")