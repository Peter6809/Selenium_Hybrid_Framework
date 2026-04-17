from selenium.webdriver.common.by import By

class MTBgearedCyclesPageLocators :

    MTB_GEARED_BUTTON = (By.CSS_SELECTOR, 'li > a[href="https://avoncycles.com/category/geared-cycles.html"]')
    FIRST_PRODUCT_IN_MTB_GEARED_CYCLE = (By.XPATH,'//div[@class="row"]//div[@class="buy-links"]/a')
    COUPON_CODE_INPUT_FIELD = (By.CSS_SELECTOR,"input[id='coupon-value']")
    APPLY_COUPON_BUTTON = (By.CSS_SELECTOR,'span[id="coupon-button"]')
    COUPON_ERROR_MESSAGE_CONTAINER = (By.CSS_SELECTOR,'div[class="coupon-msg text-danger"]')
