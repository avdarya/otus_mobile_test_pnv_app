from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_swipe_and_click_calendar(driver, report):
    element = scroll_to_element(driver, 'Calendar')
    element.click()
    WebDriverWait(driver, 5).until(
        EC.visibility_of_element_located((AppiumBy.ID, 'android:id/button1'))
    ).click()

    next_btn = WebDriverWait(driver, 30).until(
        EC.presence_of_element_located(
            (AppiumBy.XPATH, '//android.widget.Button[@text="NEXT"]')
        )
    )

    assert driver.find_element(AppiumBy.CLASS_NAME, "android.webkit.WebView")
    assert next_btn.is_displayed()

def scroll_to_element(driver, element_name):
    while True:
        elements = driver.find_elements(AppiumBy.ID, 'com.csdroid.pkg:id/tv_title')
        names_before = [e.text for e in elements]
        driver.swipe(
            start_x=elements[1].rect['x'],
            start_y=elements[1].rect['y'],
            end_x=elements[0].rect['x'],
            end_y=elements[0].rect['y'],
        )

        elements = driver.find_elements(AppiumBy.ID, 'com.csdroid.pkg:id/tv_title')
        names_after = [e.text for e in elements]
        for element in elements:
            if element.text == element_name:
                return element

        if names_before == names_after:
            raise AssertionError(f'Element {element_name} not found')
