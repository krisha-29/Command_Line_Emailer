import sys
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# ---------------- ARGUMENT CHECK ----------------
if len(sys.argv) < 2:
    print("Usage: python commandLineEmailer.py receiver_email")
    sys.exit()

receiver_email = sys.argv[1]

# ---------------- YOUR CREDENTIALS ----------------
your_email = "your_email@gmail.com"
your_password = "your_app_password_here"   # Use Google App Password

# ---------------- CHROME SETUP ----------------
options = Options()
options.add_argument("--start-maximized")

service = Service()  # assumes chromedriver in PATH
driver = webdriver.Chrome(service=service, options=options)

wait = WebDriverWait(driver, 20)

# ---------------- OPEN GMAIL ----------------
driver.get("https://mail.google.com/")

# ---------------- LOGIN EMAIL ----------------
email_box = wait.until(
    EC.presence_of_element_located((By.ID, "identifierId"))
)
email_box.send_keys(your_email)
email_box.send_keys(Keys.ENTER)

# ---------------- LOGIN PASSWORD ----------------
password_box = wait.until(
    EC.presence_of_element_located((By.NAME, "Passwd"))
)
password_box.send_keys(your_password)
password_box.send_keys(Keys.ENTER)

# ---------------- WAIT FOR INBOX LOAD ----------------
compose_button = wait.until(
    EC.element_to_be_clickable((By.XPATH, "//div[text()='Compose']"))
)

# ---------------- CLICK COMPOSE ----------------
compose_button.click()

# ---------------- ENTER RECEIVER ----------------
to_field = wait.until(
    EC.presence_of_element_located((By.NAME, "to"))
)
to_field.send_keys(receiver_email)

# ---------------- ENTER SUBJECT ----------------
subject_field = driver.find_element(By.NAME, "subjectbox")
subject_field.send_keys("Test Email from Selenium")

# ---------------- ENTER MESSAGE ----------------
message_body = driver.find_element(By.XPATH, "//div[@aria-label='Message Body']")
message_body.send_keys(
    "Hello,\n\nThis email was sent automatically using Selenium.\n\nRegards"
)

# ---------------- SEND EMAIL ----------------
message_body.send_keys(Keys.CONTROL, Keys.ENTER)

print("Email sent successfully!")

driver.quit()
