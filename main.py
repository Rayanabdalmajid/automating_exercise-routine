import os
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from time import sleep


ACCOUNT_EMAIL = "leannan@test.com"
ACCOUNT_PASSWORD = "snackandlift"
GYM_URL = "https://appbrewery.github.io/gym/"

chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option(name="detach", value=True)


user_data_dir = os.path.join(os.getcwd(), "chrome_profile")
chrome_options.add_argument(f"--user-data-dir={user_data_dir}")

driver = webdriver.Chrome(options=chrome_options)
driver.get(GYM_URL)

wait = WebDriverWait(driver,3)

login_button = wait.until(EC.presence_of_element_located((By.ID, "login-button")))
login_button.click()

def login():
    email_input = wait.until(EC.presence_of_element_located((By.ID,"email-input")))
    email_input.clear()
    email_input.send_keys(ACCOUNT_EMAIL)

    password_input = driver.find_element(By.ID, value="password-input")
    password_input.clear()
    password_input.send_keys(ACCOUNT_PASSWORD)

    login_submit_button = driver.find_element(By.ID, value="submit-button")
    login_submit_button.click()

def retry(func, retries=7, description=None):
    for j in range(retries):
        func()
        sleep(0.1)
        try:
            wait.until(EC.presence_of_element_located(((By.ID, "schedule-link"))))
            break
        except Exception:
            print("e")
            continue


retry(login)

classes_booked = 0
waitlists_joined = 0
already_booked_or_waitlisted = 0
new_booking = []
new_waitlist = []
class_time = driver.find_elements(By.CSS_SELECTOR, value="p[id^=class-time-]")
for item in reversed(class_time):
    if "6:00 PM" in item.text:
        root = item.find_element(By.XPATH, value="./ancestor::div[4]")
        first_parent = item.find_element(By.XPATH, value="./ancestor::div[2]")
        class_date = root.find_element(By.CSS_SELECTOR, value="h2[id^='day-title']").text
        class_type = first_parent.find_element(By.CSS_SELECTOR, value="h3[id^='class-name']").text

        if "tue" in root.get_attribute("id") or "thu" in root.get_attribute("id"):
            book_button = first_parent.find_element(By.CSS_SELECTOR, value="button[id^='book-button-']")
            driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", book_button)
            if "available" in book_button.get_attribute("class"):
                book_button.click()
                print(f"✓ Successfully Booked: {class_type} on {class_date}")
                classes_booked += 1
                new_booking.append(f"[New Booking] {class_type} on {class_date}")

            elif "booked" in book_button.get_attribute("class"):
                already_booked_or_waitlisted += 1
                print(f"✓ Already booked: {class_type} on {class_date}")

            elif "waitlisted" in book_button.get_attribute("class"):
                already_booked_or_waitlisted += 1
                print(f"✓ Already on waitlist: {class_type} on {class_date}")

            elif "waitlist" in book_button.get_attribute("class"):
                waitlists_joined += 1
                print(f"✓ Joined waitlist for: {class_type} on {class_date}")
                new_waitlist.append(f"[New Waitlist] {class_type} on {class_date}")
#
sleep(2)
verified = []
bookings_page = wait.until(EC.presence_of_element_located((By.ID, "my-bookings-link")))
bookings_page.click()
classes = driver.find_elements(By.CSS_SELECTOR, value="h3[id^='booking-class-name-']")
for c in classes:
    if c.text == class_type:
        verified.append(f"✓ Verified: {c.text}")


print("--- BOOKING SUMMARY ---")
print(f"Classes booked: {classes_booked}")
print(f"Waitlists joined: {waitlists_joined}")
print(f"Already booked/waitlisted: {already_booked_or_waitlisted}\n")
print(f"Total Tuesday 6pm classes processed: {classes_booked + waitlists_joined + already_booked_or_waitlisted}")


print("--- DETAILED CLASS LIST ---")
try:
    for _ in new_booking:
        print(f"•{_}")
except NameError:
    print("No new bookings were made today")

try:
    for i in new_waitlist:
        print(f"•{i}")
except NameError:
    print("No new waitlists joined today")
print("--- VERIFYING ON MY BOOKINGS PAGE ---")
for _ in verified:
    print(_)

print("--- VERIFICATION RESULT ---")
print(f"Expected: {len(new_booking)} bookings")
print(f"Found: {len(verified)} bookings")
if len(new_booking) == len(verified):
    print("SUCCESS: All bookings verified!")
if len(new_booking) != len(verified):
    print(f"Mismatch: Missing {len(new_booking)-len(verified)} bookings")


