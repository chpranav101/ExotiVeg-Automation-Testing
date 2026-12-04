import uuid
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By


def test_registration_page_elements(driver):

    driver.get("http://localhost/ExotiVeg/register.php")

    # Verify page title
    assert "Register | ExotiVeg" in driver.title

    # Verify full name field
    name = driver.find_element(By.NAME, "name")
    assert name.is_displayed()

    # Verify email field
    email = driver.find_element(By.NAME, "email")
    assert email.is_displayed()

    # Verify phone field
    phone = driver.find_element(By.NAME, "phone")
    assert phone.is_displayed()

    # Verify password field
    password = driver.find_element(By.NAME, "password")
    assert password.is_displayed()

    # Verify confirm password field
    confirm_password = driver.find_element(
        By.NAME, "confirm_password"
    )
    assert confirm_password.is_displayed()

    # Verify registration button
    register_button = driver.find_element(
        By.CSS_SELECTOR,
        "button[type='submit']"
    )
    assert register_button.is_displayed()

    print("Registration page elements verified successfully!")



# Registration with Valid Customer Details
def test_valid_customer_registration(driver):

    driver.get("http://localhost/ExotiVeg/register.php")

    # Generate a unique email for every test execution
    unique_email = f"test_customer_{uuid.uuid4().hex[:8]}@example.com"

    # Enter customer details
    driver.find_element(By.NAME, "name").send_keys("Test Customer")

    driver.find_element(By.NAME, "email").send_keys(unique_email)

    driver.find_element(By.NAME, "phone").send_keys("9876543210")

    driver.find_element(By.NAME, "password").send_keys("Test@123")

    driver.find_element(
        By.NAME, "confirm_password"
    ).send_keys("Test@123")

    # Submit registration form
    driver.find_element(
        By.CSS_SELECTOR, "button[type='submit']"
    ).click()

    # Wait for success message
    success_message = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(
            (By.CSS_SELECTOR, ".alert-success")
        )
    )

    # Verify success message
    assert success_message.text == (
        "Registration successful! You can now login."
    )

    # Verify customer remains on registration page
    assert "register.php" in driver.current_url

    print("Customer registration successful!")



# TC07: Registration with an existing email

def test_registration_with_existing_email(driver):

    driver.get("http://localhost/ExotiVeg/register.php")

    # Enter customer details using an existing email
    driver.find_element(
        By.NAME, "name"
    ).send_keys("Existing Customer")

    driver.find_element(
        By.NAME, "email"
    ).send_keys("chpranav@gmail.com")

    driver.find_element(
        By.NAME, "phone"
    ).send_keys("9876543210")

    driver.find_element(
        By.NAME, "password"
    ).send_keys("Test@123")

    driver.find_element(
        By.NAME, "confirm_password"
    ).send_keys("Test@123")

    # Submit registration form
    driver.find_element(
        By.CSS_SELECTOR, "button[type='submit']"
    ).click()

    # Wait for the error message
    error_message = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(
            (By.CSS_SELECTOR, ".alert-danger")
        )
    )

    # Verify duplicate email error
    assert error_message.text == (
        "An account with this email already exists."
    )

    # Verify registration was unsuccessful
    assert "register.php" in driver.current_url

    print("Existing email registration correctly rejected!")



# TC08: Registration with empty fields

def test_registration_with_empty_fields(driver):

    driver.get("http://localhost/ExotiVeg/register.php")

    # Click the register button without entering any details
    driver.find_element(
        By.CSS_SELECTOR, "button[type='submit']"
    ).click()

    # Verify required field validation
    name = driver.find_element(By.NAME, "name")
    email = driver.find_element(By.NAME, "email")
    password = driver.find_element(By.NAME, "password")
    confirm_password = driver.find_element(
        By.NAME, "confirm_password"
    )

    assert name.get_attribute("required") is not None
    assert email.get_attribute("required") is not None
    assert password.get_attribute("required") is not None
    assert confirm_password.get_attribute("required") is not None

    # Verify the form remains on the registration page
    assert "register.php" in driver.current_url

    print("Empty registration fields correctly validated!")



# TC09: Registration with invalid email format

def test_registration_with_invalid_email(driver):

    driver.get("http://localhost/ExotiVeg/register.php")

    driver.find_element(
        By.NAME, "name"
    ).send_keys("Test Customer")

    email = driver.find_element(By.NAME, "email")
    email.send_keys("pranav-invalid-email")

    driver.find_element(
        By.NAME, "phone"
    ).send_keys("9876543210")

    driver.find_element(
        By.NAME, "password"
    ).send_keys("Test@123")

    driver.find_element(
        By.NAME, "confirm_password"
    ).send_keys("Test@123")

    # Submit registration form
    driver.find_element(
        By.CSS_SELECTOR, "button[type='submit']"
    ).click()

    # Verify invalid email format
    assert email.get_attribute("type") == "email"

    assert email.get_attribute("required") is not None

    # Verify registration was not successful
    assert "register.php" in driver.current_url

    print("Invalid email format correctly rejected!")



# Password and Confirm-Password Validation.

# TC10a: Password and confirm-password mismatch

def test_password_mismatch(driver):

    driver.get("http://localhost/ExotiVeg/register.php")

    driver.find_element(
        By.NAME, "name"
    ).send_keys("Test Customer")

    driver.find_element(
        By.NAME, "email"
    ).send_keys("mismatch_test@example.com")

    driver.find_element(
        By.NAME, "phone"
    ).send_keys("9876543210")

    driver.find_element(
        By.NAME, "password"
    ).send_keys("Test@123")

    driver.find_element(
        By.NAME, "confirm_password"
    ).send_keys("Different@123")

    # Submit registration form
    driver.find_element(
        By.CSS_SELECTOR, "button[type='submit']"
    ).click()

    # Verify password mismatch message
    error_message = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(
            (By.CSS_SELECTOR, ".alert-danger")
        )
    )

    assert error_message.text == "Passwords do not match."

    print("Password mismatch correctly rejected!")


# TC10b: Password shorter than 6 characters

def test_short_password(driver):

    driver.get("http://localhost/ExotiVeg/register.php")

    driver.find_element(
        By.NAME, "name"
    ).send_keys("Test Customer")

    driver.find_element(
        By.NAME, "email"
    ).send_keys("short_password_test@example.com")

    driver.find_element(
        By.NAME, "phone"
    ).send_keys("9876543210")

    driver.find_element(
        By.NAME, "password"
    ).send_keys("12345")

    driver.find_element(
        By.NAME, "confirm_password"
    ).send_keys("12345")

    # Submit registration form
    driver.find_element(
        By.CSS_SELECTOR, "button[type='submit']"
    ).click()

    # Verify password length error
    error_message = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(
            (By.CSS_SELECTOR, ".alert-danger")
        )
    )

    assert error_message.text == (
        "Password must contain at least 6 characters."
    )

    print("Short password correctly rejected!")



# Verify Successful Registration Behavior by executing following in terminal


#  (venv) PS D:\ExotiVeg_Automation> pytest tests/test_registration.py -v

