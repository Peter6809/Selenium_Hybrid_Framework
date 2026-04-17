from selenium.webdriver.common.by import By

class ByCategoryFooterSectionLocators :

    ROADSTER_CYCLES_BUTTON = (By.CSS_SELECTOR, 'li > a[href="https://avoncycles.com/category/roadsters-cycles.html"]')
    PRICE_FILTER_MENU = (By.CSS_SELECTOR,'div[class="accordion-title js-accordion-title"]')
    PRICE_FILTER_FIRST_OPTION_BUTTON = (By.CSS_SELECTOR, 'input[value="1000-10000"]')
    FIRST_PRODUCT_IN_ROADSTER_CYCLES = (By.CSS_SELECTOR,"div[class='product-name-rating d-flex flex-wrap justify-content-between align-items-center']")
    FIRST_PRODUCT_HEADING = (By.TAG_NAME,"h1")

    MTB_GEARED_BUTTON = (By.CSS_SELECTOR, 'li > a[href="https://avoncycles.com/category/geared-cycles.html"]')
    BLOGS_LINK = (By.CSS_SELECTOR, 'li > a[href="https://avoncycles.com/blog/"]')
    BLOGS_HEADING = (By.XPATH, "//h1")

    KIDS_CYCLES_LINKS = (By.CSS_SELECTOR, 'li > a[href="https://avoncycles.com/category/kids-cycles.html"]')
    INTERNATIONAL_BUSINESS_BUTTON = (By.XPATH, "//a[text()='International Business']")
    AVON_LOGO = (By.CLASS_NAME, "left-section")

    FAT_BIKES_LINK = (By.CSS_SELECTOR,'li > a[href="https://avoncycles.com/category/fat-bike.html"]')
    COLOR_FILTER_BUTTON = (By.XPATH,"//p[text()='Color Swatches']")
    COLOR_OPTION = (By.ID,"radio22")
    PRODUCT_CONTAINER = (By.CSS_SELECTOR,'div[class="product-name-rating d-flex flex-wrap justify-content-between align-items-center"]')
    BUY_NOW = (By.CSS_SELECTOR,'div[class="buy-links"]')
    COOKIES_DECLINE_BUTTON = (By.ID,"declineCookies")

    SORT_MENU = (By.CLASS_NAME,"filter-option")
    SORT_OPTION = (By.ID,"bs-select-1-1")
