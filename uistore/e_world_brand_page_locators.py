from selenium.webdriver.common.by import By

class EworldBrandPageLocators :

    E_WORLD_AVON_BUTTON = (By.XPATH,'//a[@href="http://eworldofavon.com/"]')
    E_WORLD_OF_AVON_BUTTON = (By.XPATH, '//div[contains(text(), "Brand")]/following-sibling::ul//li/following-sibling::li//a[text()="E-world of Avon"]')
    HELP_SECTION = (By.XPATH,'//div[@class="footer__blocks-wrapper grid grid--1-col grid--2-col grid--4-col-tablet scroll-trigger animate--slide-in"]')
    STORE_LOCATOR_LINK = (By.CSS_SELECTOR,'ul[class="footer-block__details-content list-unstyled"] > li > a[href="/pages/locations"]')
    SELECT_STATE_DROPDOWN = (By.XPATH,"//select[@name='state']")
    SELECT_CITY_DROPDOWN = (By.CSS_SELECTOR,"select[id='city']")
    PINCODE_INPUT_FIELD = (By.XPATH,'//input[@placeholder="Search Pincode"]')
    SEARCH_BUTTON = (By.XPATH,"//button[text()='Search']")