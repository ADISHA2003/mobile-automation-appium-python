from appium.webdriver.common.appiumby import AppiumBy

def test_open_whatsapp(driver):
    driver.find_element(
        AppiumBy.ACCESSIBILITY_ID,
        "WhatsApp"
    ).click()

    driver.find_element(
        AppiumBy.XPATH,
        '//android.widget.TextView[@resource-id="com.whatsapp:id/conversations_row_contact_name" and @text="+91 92896 65096 (You)"]'
    ).click()

    message_input = driver.find_element(
        AppiumBy.XPATH,
        '//android.widget.EditText[@resource-id="com.whatsapp:id/entry"]'
    )
    message_input.click()
    message_input.send_keys("hello adi")

    driver.find_element(
        AppiumBy.ACCESSIBILITY_ID,
        "Send"
    ).click()
