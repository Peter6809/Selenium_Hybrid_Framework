from selenium.webdriver.common.by import By

class FatBikePageLocators :

    FAT_BIKES_LINK = (By.CSS_SELECTOR,'li > a[href="https://avoncycles.com/category/fat-bike.html"]')
    ACCESSORIES_BUTTON = (By.CSS_SELECTOR,'a[href="https://avoncycles.com/category/accessories.html"]')
    PRICE_FILTER_OPTION = (By.CSS_SELECTOR,'input[value="1000-10000"]')
    FIRST_ACCESSORIES_BUY_NOW = (By.XPATH,'//div[@class="buy-links"]//a[@href="https://avoncycles.com/product/bicycle-pouch-mobile-holder-back-seat.html"]')
    STOCK_VERIFY = (By.CSS_SELECTOR,'div[class="stock-status"]')
    