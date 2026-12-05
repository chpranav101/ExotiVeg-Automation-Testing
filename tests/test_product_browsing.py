from selenium.webdriver.common.by import By


# PB-01: Verify Product Listing Page
def test_product_listing_page_loads(driver):

    driver.get("http://localhost/ExotiVeg/products.php")

    assert "Products | ExotiVeg" in driver.title

    heading = driver.find_element(By.TAG_NAME, "h1")

    assert heading.text == "Exotic Vegetables"


# PB-02: Verify Search and Category Filters
def test_product_search_and_category_filters(driver):

    driver.get("http://localhost/ExotiVeg/products.php")

    search_input = driver.find_element(
        By.NAME, "search"
    )

    category_dropdown = driver.find_element(
        By.NAME, "category"
    )

    assert search_input.is_displayed()

    assert category_dropdown.is_displayed()


# PB-03: Verify Product Listing Elements
def test_product_listing_elements(driver):

    driver.get("http://localhost/ExotiVeg/products.php")

    product_cards = driver.find_elements(
        By.CSS_SELECTOR, ".product-card"
    )

    if product_cards:

        for card in product_cards:

            product_name = card.find_element(
                By.CSS_SELECTOR, ".card-title"
            )

            product_price = card.find_element(
                By.CSS_SELECTOR, "strong"
            )

            assert product_name.text.strip() != ""

            assert product_price.text.strip() != ""

    else:

        no_products_message = driver.find_element(
            By.CSS_SELECTOR, ".alert-warning"
        )

        assert no_products_message.text == "No products found."

# PB-04: Verify Product Details Navigation
def test_product_details_navigation(driver):

    driver.get("http://localhost/ExotiVeg/products.php")

    product_links = driver.find_elements(
        By.CSS_SELECTOR,
        ".product-card .card-title a"
    )

    assert product_links, "No product links found"

    product_link = product_links[0]

    product_url = product_link.get_attribute("href")

    assert product_url, "Product link does not have a valid URL"

    # Scroll the product link into view
    driver.execute_script(
        "arguments[0].scrollIntoView({block: 'center'});",
        product_link
    )

    # Wait for the page to settle
    import time
    time.sleep(1)

    # Identify the element at the center of the product link
    element_info = driver.execute_script("""
        const link = arguments[0];
        const rect = link.getBoundingClientRect();

        const x = rect.left + rect.width / 2;
        const y = rect.top + rect.height / 2;

        const element = document.elementFromPoint(x, y);

        return {
            linkTop: rect.top,
            linkBottom: rect.bottom,
            linkLeft: rect.left,
            linkRight: rect.right,
            viewportHeight: window.innerHeight,
            elementAtCenter: element ? element.outerHTML : null
        };
    """, product_link)

    print("Product URL:", product_url)

    print("Click diagnostic information:", element_info)

    # Attempt normal Selenium click
    product_link.click()

    # Verify navigation
    assert "product-details.php" in driver.current_url


# PB-05: Verify Product Details Information
def test_product_details_information(driver):

    driver.get("http://localhost/ExotiVeg/products.php")

    product_links = driver.find_elements(
        By.CSS_SELECTOR,
        ".product-card .card-title a"
    )

    assert product_links, "No product links found"

    product_link = product_links[0]

    product_url = product_link.get_attribute("href")

    # Navigate directly to the product details page
    driver.get(product_url)

    # Verify product name
    product_name = driver.find_element(
        By.TAG_NAME, "h1"
    )

    assert product_name.is_displayed()
    assert product_name.text.strip() != ""

    # Verify product description
    product_description = driver.find_element(
        By.CSS_SELECTOR, ".text-muted.fs-5"
    )

    assert product_description.is_displayed()
    assert product_description.text.strip() != ""

    # Verify product price
    product_price = driver.find_element(
        By.CSS_SELECTOR, ".fs-2.fw-bold.text-success"
    )

    assert product_price.is_displayed()
    assert "₹" in product_price.text

    # Verify product category
    category_elements = driver.find_elements(
        By.CSS_SELECTOR, ".text-success.fw-semibold"
    )

    assert category_elements
    assert category_elements[0].text.strip() != ""

    # Verify product origin
    origin_label = driver.find_element(
        By.XPATH,
        "//*[normalize-space()='Origin']/following-sibling::div"
    )

    assert origin_label.is_displayed()
    assert origin_label.text.strip() != ""

    # Verify shelf life
    shelf_life = driver.find_element(
        By.XPATH,
        "//*[normalize-space()='Shelf Life']/following-sibling::div"
    )

    assert shelf_life.is_displayed()
    assert shelf_life.text.strip() != ""

    # Verify available stock
    stock = driver.find_element(
        By.XPATH,
        "//*[normalize-space()='Available Stock']/following-sibling::div"
    )

    assert stock.is_displayed()
    assert stock.text.strip() != ""

# PB-06: Verify Product Image Display
def test_product_image_display(driver):

    driver.get("http://localhost/ExotiVeg/products.php")

    product_links = driver.find_elements(
        By.CSS_SELECTOR,
        ".product-card .card-title a"
    )

    assert product_links, "No product links found"

    product_url = product_links[0].get_attribute("href")

    driver.get(product_url)

    # Locate the product image
    product_image = driver.find_element(
        By.CSS_SELECTOR,
        "img.img-fluid.rounded"
    )

    # Verify image is displayed
    assert product_image.is_displayed()

    # Verify image has a source
    image_source = product_image.get_attribute("src")

    assert image_source, "Product image source is missing"

    # Verify image has loaded successfully
    image_loaded = driver.execute_script(
        "return arguments[0].complete && arguments[0].naturalWidth > 0;",
        product_image
    )

    assert image_loaded, "Product image did not load successfully"


# PB-07: Verify Add to Cart Button
def test_add_to_cart_button_displayed(driver):
    driver.get("http://localhost/ExotiVeg/products.php")

    product_links = driver.find_elements(By.CSS_SELECTOR, ".product-card .card-title a")
    assert product_links, "No product links found"

    driver.get(product_links[0].get_attribute("href"))

    add_to_cart_button = driver.find_element(
        By.CSS_SELECTOR,
        'a[href*="cart.php?add="]'
    )

    assert add_to_cart_button.is_displayed()
    assert "Add to Cart" in add_to_cart_button.text