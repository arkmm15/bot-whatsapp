from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import time

def send_message(phone_number, message):
    options = Options()
    options.add_argument("--headless")  # Run in background
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")

    driver = webdriver.Chrome(ChromeDriverManager().install(), options=options)
    driver.get("https://web.whatsapp.com")

    wait = WebDriverWait(driver, 600)
    x_arg = '//span[contains(@title, "{}")]'.format(phone_number)
    group_title = wait.until(EC.presence_of_element_located((
        By.XPATH, x_arg)))
    group_title.click()

    inp_xpath = '//div[@class="_13mgZ"]/div[@class=""]')
    input_box = wait.until(EC.presence_of_element_located((
        By.XPATH, inp_xpath)))
    input_box.send_keys(message)
    time.sleep(1)

    send_button_xpath = '//button[@class="_4sWnG"]'
    send_button = wait.until(EC.presence_of_element_located((
        By.XPATH, send_button_xpath)))
    send_button.click()
    time.sleep(2)

    driver.quit()

if __name__ == "__main__":
    phone_number = input("Masukkan nomor telepon: ")
    message = input("Masukkan pesan: ")
    send_message(phone_number, message)
