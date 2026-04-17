from selenium import webdriver
from utilities.web_actions import WebDriverHelper

class Sample :

    def __init__(self,driver,logger):
        self.helper = WebDriverHelper(driver)
        self.logger = logger

    def verify_title(self):
        try:
            page_title = self.helper.driver.title
            page = "Avon"
            assert page in page_title
        except Exception as e:
            self.logger.error(f'Error occurred: {e}')
            raise