from selenium.webdriver.common.by import By

class CategoriesLinksLocators :

    MTB_SINGLE_SPEED_LINK = (By.XPATH,"//li//a[text()='MTB Cycles (Single Speed)']")
    MTB_GEARED_LINK = (By.XPATH,"//li//a[text()='MTB (Geared)']")
    LADIES_CYCLES_LINK = (By.XPATH,"//li//a[text()='Ladies Cycles']")
    KIDS_CYCLE_LINK = (By.XPATH,"//li//a[text()='Kids Cycles']")
    ELECTRIC_CYCLE_LINK = (By.XPATH,"//li//a[text()='Electric Cycles']")
    FAT_BIKE_LINK = (By.XPATH,"//li//a[text()='Fat Bike']")
    ROADSTER_CYCLES_LINK = (By.XPATH,"//li//a[text()='Roadsters Cycles']")
