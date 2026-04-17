from selenium.webdriver.common.by import By

class SampleLocators :

    International = (By.XPATH,"//a[text()='International Business']")
    search_icon = (By.CSS_SELECTOR,'a > span[class="icon-icon-Search"]')
    search_box = (By.XPATH,'//input[@name="keyword"]')
