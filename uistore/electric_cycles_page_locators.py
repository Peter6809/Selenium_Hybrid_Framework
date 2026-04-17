from selenium.webdriver.common.by import By

class ElectricCyclesPageLocators :

    ELECTRIC_CYCLES_LINK = (By.CSS_SELECTOR,'li > a[href="https://avoncycles.com/category/electric-cycles.html"]')
    HEIGHTS_FILTER_MENU = (By.XPATH,"//p[text()='Height (in feets)']")
    HEIGHT_FILTER_OPTION = (By.CSS_SELECTOR,'input[value="0.00"]')
    AGE_FILTER_MENU = (By.CSS_SELECTOR,"//p[text()='Age']")
    AGE_FILTER_OPTION = (By.CSS_SELECTOR,'input[value="12-60"]')
    SIZE_FILTER_MENU = (By.XPATH,"//p[text()='Size']")
    SIZE_FILTER_OPTION = (By.CSS_SELECTOR,'input[value="26T"]')
    FIRST_PRODUCT_CONTAINER = (By.CSS_SELECTOR,'div[class="image"] a[href="https://avoncycles.com/product/cyclelec-connect-gents-bike-26t.html"]')
