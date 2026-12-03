def test_exotiveg_website_opens(driver):

    driver.get("http://localhost/ExotiVeg/")

    assert "localhost" in driver.current_url