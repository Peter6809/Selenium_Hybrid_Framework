from selenium.webdriver.common.by import By

class AvonZapDKPageLocators :

    E_WORLD_OF_AVON_BUTTON = (By.XPATH, '//div[contains(text(), "Brand")]/following-sibling::ul//li/following-sibling::li//a[text()="E-world of Avon"]')
    FOOTER = (By.XPATH,"//h2[text() = 'Electric Scooters']")
    ENQUIRE_NOW_BUTTON = (By.XPATH,"//button[text()=' Enquire now']")
    GET_IN_TOUCH_HEADING = (By.CSS_SELECTOR,'div[class="sk-form-header"]')
    AVON_ZAP_DK = (By.XPATH,"//li//a[@class='link link--text list-menu__item list-menu__item--link' and contains(text(), 'Zap')]")
    AVON_E_CARGO = (By.XPATH,"//li//a[@class='link link--text list-menu__item list-menu__item--link' and contains(text(), 'Cargo')]")
