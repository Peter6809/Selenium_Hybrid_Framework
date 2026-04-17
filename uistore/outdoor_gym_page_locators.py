from selenium.webdriver.common.by import By

class OutdoorGymPageLocators :

    QUICK_LINKS_BUTTON = (By.XPATH,"//strong[text()='Quick links']")
    ABOUT_US_LINK = (By.CSS_SELECTOR,'a[href="/about"]')
    ABOUT_US_HEADING = (By.XPATH,"//h1[text()='About Us']")
    