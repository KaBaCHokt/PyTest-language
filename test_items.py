from selenium.webdriver.common.by import By


def test_product_page_contains_add_to_basket_button(browser):
    link = "http://selenium1py.pythonanywhere.com/catalogue/coders-at-work_207/"
    browser.get(link)

    # Добавляем задержку для визуальной проверки языка
    import time
    time.sleep(30)

    add_to_basket_button = browser.find_elements(By.CSS_SELECTOR, "button.btn-add-to-basket")
    assert len(add_to_basket_button) > 0, "Add to basket button not found on the page"
    assert add_to_basket_button[0].is_displayed(), "Add to basket button is not visible"
    assert add_to_basket_button[0].is_enabled(), "Add to basket button is not enabled"