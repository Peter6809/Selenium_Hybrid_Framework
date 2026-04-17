from selenium.webdriver.common.by import By

class HomePageLocators :

    CYCLES_BY_BRAND_TEXT = (By.XPATH, "//a[contains(text(), 'Brand')]")
    BRAND_LINKS = (By.XPATH, '//div[contains(text(), "Brand")]/following-sibling::ul//li')

    AVON_BRAND_LINK = (By.XPATH, '//a[@href="https://avoncycles.com/brand/avon.html"]')
    SORT_DROPDOWN_MENU = (By.XPATH,"//div[text()='Sort']")
    PRICE_ASCENDING_OPTION = (By.XPATH,"//span[text()='Price ascending']")
    FIRST_PRODUCT_CONTAINER = (By.XPATH, "//div[@class='col-sm-6 col-md-6 col-lg-6 col-xl-4']//a[text()='VAANGO']")
    BUY_NOW_SECTION = (By.XPATH,"//div[text()='Trending Products']")
    BUY_NOW_BUTTON = (By.XPATH,"//a[@class='default-btn' and text()='Buy Now' and contains(@onclick, '9dc04393-7ebc-426e-b3e7-f2bb18bbf46f')]")
    SELECT_ADDRESS_HEADING = (By.XPATH, "//p[text()='Select Address']")

    CYCLUX_BRAND_LINK = (By.XPATH, '//div[contains(text(), "Brand")]/following-sibling::ul//li/following-sibling::li//a[text()="Cyclux"]')
    AVON_FITNESS_MACHINES_LINK = (By.XPATH, '//div[contains(text(), "Brand")]/following-sibling::ul//li/following-sibling::li//a[text()="Avon Fitness Machines"]')
    CLOSE_BUTTON = (By.CSS_SELECTOR, "button[class='close']")
    DOMESTIC_GYM_BUTTON = (By.XPATH, "//a[text()='Domestic Gym ']")
    CARDIO_LINE_BUTTON = (By.XPATH, "//a[text()='Domestic Gym ']/following-sibling::ul//span[text()='Cardio Line']")
    TREADMILLS_BUTTON = (By.XPATH,"//a[text()='Domestic Gym ']/following-sibling::ul//a/following-sibling::ul//a[text()='Treadmills ']")
    TREADMILLS_HEADING = (By.TAG_NAME, "h1")

    E_WORLD_OF_AVON_BUTTON = (By.XPATH, '//div[contains(text(), "Brand")]/following-sibling::ul//li/following-sibling::li//a[text()="E-world of Avon"]')
    EMAIL_BUTTON = (By.CSS_SELECTOR, 'a[href="mailto:eworldofavon@avoncycles.com"]')

    CYCLELEC_BRAND_LINK = (By.XPATH, '//div[contains(text(), "Brand")]/following-sibling::ul//li/following-sibling::li//a[text()="Cyclelec"]')
    CYCLELEC_HEADING = (By.XPATH,"//h1[text()='Cyclelec']")
    SIZE_FILTER_BUTTON = (By.CSS_SELECTOR, 'img[alt="Size-icon"]')
    SIZE_FILTER_OPTION_VALUE = (By.CSS_SELECTOR, 'input[value="46cm"]')
    AVON_HEADING = (By.XPATH,"//div[text()='1 Colors Available']")
    FIRST_PRODUCT_OF_AVON_CATEGORY = (By.CSS_SELECTOR,'div[class="product-name-rating d-flex flex-wrap justify-content-between align-items-center hasLabel"]')

    KIDS_CYCLES_LINKS = (By.CSS_SELECTOR, 'li > a[href="https://avoncycles.com/category/kids-cycles.html"]')
    INTERNATIONAL_BUSINESS_BUTTON = (By.XPATH, "//a[text()='International Business']")
    AVON_LOGO = (By.CLASS_NAME, "left-section")

    AVON_NAV_LOGO = (By.CLASS_NAME,"navbar-brand")
    LADIES_CYCLES_LINK = (By.CSS_SELECTOR,'li > a[href="https://avoncycles.com/category/ladies-cycles.html"]')


    CAMBIO_BRAND_LINK = (By.XPATH,"//a[text()='Cambio']")
