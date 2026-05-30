import os
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec
from selenium.webdriver.common.keys import Keys
from selenium.common.exceptions import ElementClickInterceptedException, NoSuchElementException
from dotenv import load_dotenv
from time import sleep


load_dotenv()
MY_EMAIL = os.getenv("MY_EMAIL")
MY_PASSWORD = os.getenv("MY_PASSWORD")
TINDOG_URL = "https://app.100daysofpython.dev/services/tindog/u/gQTM9WQUMNmopGJ9wqOX2B-QoV1q3vSf"


# chrome_options = webdriver.ChromeOptions()
# chrome_options.add_experimental_option("detach", True)
# user_data_dir = os.path.join(os.getcwd(), "chrome_profile")
# chrome_options.add_argument(f"--user-data-dir={user_data_dir}")

driver = webdriver.Chrome()
driver.maximize_window()
driver.get(TINDOG_URL)




wait = WebDriverWait(driver, 2)

login_button = wait.until(ec.element_to_be_clickable((By.XPATH, "/html/body/header/button")))
login_button.click()

sleep(1)
facebook_login_button = driver.find_element(By.CSS_SELECTOR, ".btn-facebark")
facebook_login_button.click()
sleep(2)

base_window = driver.window_handles[0]
fb_loging_window = driver.window_handles[1]

driver.switch_to.window(fb_loging_window)
print(driver.title)

email_input = driver.find_element(By.ID, "email")
email_input.send_keys(MY_EMAIL)
pass_input = driver.find_element(By.ID, "pass")
pass_input.send_keys(MY_PASSWORD)
pass_input.send_keys(Keys.ENTER)

driver.switch_to.window(base_window)
print(driver.title)

# dismiss the three popups
sleep(2)
driver.find_element(By.XPATH, "/html/body/main/div/div/form/button").click()
sleep(1)
driver.find_element(By.XPATH, "//button[text()='Not interested']").click()
sleep(1)
driver.find_element(By.XPATH, "//button[text()='I Accept']").click()
sleep(2)

for x in range(20):
    sleep(1)
    try:
        like_button = driver.find_element(By.CLASS_NAME, "btn-like")
        like_button.click()
    except ElementClickInterceptedException:

        try:
            driver.find_element(By.CSS_SELECTOR, value='.match-popup a').click()
        except NoSuchElementException:
            sleep(1)
    except NoSuchElementException:
        sleep(1)

driver.quit()



