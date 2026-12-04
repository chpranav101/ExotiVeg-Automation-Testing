import os

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options


def test_login_page_elements():

    options = Options()
    options.add_experimental_option("detach", True)

    driver = webdriver.Chrome(options=options)

    driver.get("http://localhost/ExotiVeg/login.php")

    # Verify the page title
    assert "Login | ExotiVeg" in driver.title

    # Verify email input
    email = driver.find_element(By.NAME, "email")
    assert email.is_displayed()

    # Verify password input
    password = driver.find_element(By.NAME, "password")
    assert password.is_displayed()

    # Verify login button
    login_button = driver.find_element(
        By.CSS_SELECTOR,
        "button[type='submit']"
    )
    assert login_button.is_displayed()

    print("Login page elements verified successfully!")

    driver.quit()



# Valid Customer Login Automation.
def test_valid_customer_login(driver):

    email = os.getenv("EXOTIVEG_TEST_EMAIL")
    password = os.getenv("EXOTIVEG_TEST_PASSWORD")

    assert email and password, "Test credentials are not configured"

    driver.get("http://localhost/ExotiVeg/login.php")

    driver.find_element(By.NAME, "email").send_keys(email)

    driver.find_element(By.NAME, "password").send_keys(password)

    driver.find_element(
        By.CSS_SELECTOR,
        "button[type='submit']"
    ).click()

    WebDriverWait(driver, 10).until(
        EC.url_contains("index.php")
    )

    assert "login.php" not in driver.current_url



# Test Invalid Customer Login

def test_invalid_customer_login(driver):

    driver.get("http://localhost/ExotiVeg/login.php")

    driver.find_element(
        By.NAME, "email"
    ).send_keys("invalid_user@example.com")

    driver.find_element(
        By.NAME, "password"
    ).send_keys("wrongpassword123")

    driver.find_element(
        By.CSS_SELECTOR, "button[type='submit']"
    ).click()

    error_message = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(
            (By.CSS_SELECTOR, ".alert-danger")
        )
    )

    assert error_message.text == "Invalid email or password."

    assert "login.php" in driver.current_url


# Test Empty Login Fields

def test_empty_login_fields(driver):

    driver.get("http://localhost/ExotiVeg/login.php")

    driver.find_element(
        By.CSS_SELECTOR, "button[type='submit']"
    ).click()

    email = driver.find_element(By.NAME, "email")
    password = driver.find_element(By.NAME, "password")

    assert email.get_attribute("required") is not None
    assert password.get_attribute("required") is not None

    assert "login.php" in driver.current_url