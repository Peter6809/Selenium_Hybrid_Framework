from uistore.e_world_brand_page_locators import EworldBrandPageLocators
from uistore.home_page_locators import HomePageLocators
from utilities.web_actions import WebDriverHelper
from utilities.config_reader import read_config
from utilities.excel_reader import read_data
from utilities.screenshot import Screenshot
from utilities.highlight_screenshot import HighlightScreenshot
from time import sleep


class EworldBrandPage:

    def __init__(self, driver, logger):
        """
            Author Name: Tejesh
            Method Name: __init__
            Method Description: Initializes the EworldBrandPage class with a WebDriver helper,
                                a logger instance, and retrieves the Excel data path from config.
            Parameters: driver (WebDriver): The Selenium WebDriver instance.
                        logger (Logger): The logger instance for recording execution logs.
            Return Type: None
        """
        self.helper = WebDriverHelper(driver)
        self.logger = logger
        self.excel_path = read_config("path", "excel")

    def scroll_to_footer(self):
        """
            Author Name: Tejesh
            Method Name: scroll_to_footer
            Method Description: Scrolls the browser window until the 'Cycles by Brand' section
                                in the footer is visible.
            Parameters: None
            Return Type: None
        """
        try:
            self.helper.js_scroll_into_view(HomePageLocators.CYCLES_BY_BRAND_TEXT)
            self.logger.info('scrolled to footer')
        except Exception as e:
            self.logger.error(f"Error occurred while scrolling to footer: {e}")
            Screenshot.capture(self.helper.driver, "footer", "error")

    def click_e_world_brand_link(self):
        """
            Author Name: Tejesh
            Method Name: click_e_world_brand_link
            Method Description: Clicks the 'E-World of Avon' brand link and switches focus to
                                the latest browser window.
            Parameters: None
            Return Type: None
        """
        try:
            self.helper.click_on_element(EworldBrandPageLocators.E_WORLD_OF_AVON_BUTTON)
            self.logger.info('clicked e-world link')
            self.helper.switch_to_latest_window()
        except Exception as e:
            self.logger.error(f'Error occurred while clicking e-world brand link')
            Screenshot.capture(self.helper.driver, "click_e_world", "error")

    def scroll_to_help_section(self):
        """
            Author Name: Tejesh
            Method Name: scroll_to_help_section
            Method Description: Scrolls the view to the 'Help' section on the E-world page.
            Parameters: None
            Return Type: None
        """
        try:
            self.helper.js_scroll_into_view(EworldBrandPageLocators.HELP_SECTION)
            self.logger.info('scrolled to help section')
        except Exception as e:
            self.logger.error(f'Error occurred while scrolling to help section')
            Screenshot.capture(self.helper.driver, "scroll_to_help", "error")

    def click_store_locator(self):
        """
            Author Name: Tejesh
            Method Name: click_store_locator
            Method Description: Clicks on the 'Store Locator' link within the help section.
            Parameters: None
            Return Type: None
        """
        try:
            self.helper.click_on_element(EworldBrandPageLocators.STORE_LOCATOR_LINK)
            self.logger.info('clicked store locator')
        except Exception as e:
            self.logger.error(f'Error occurred while clicking store locator')
            Screenshot.capture(self.helper.driver, "click_store_locator", "error")

    def select_state(self):
        """
            Author Name: Tejesh
            Method Name: select_state
            Method Description: Selects the 'Telangana' state from the state selection dropdown.
            Parameters: None
            Return Type: None
        """
        try:
            self.helper.select_dropdown(EworldBrandPageLocators.SELECT_STATE_DROPDOWN, "Telangana")
            self.logger.info('selected state')
        except Exception as e:
            self.logger.error(f'Error occurred while selecting store')
            Screenshot.capture(self.helper.driver, "selecting_state", "error")

    def select_city(self):
        """
            Author Name: Tejesh
            Method Name: select_city
            Method Description: Selects the 'Mandi' city from the city selection dropdown.
            Parameters: None
            Return Type: None
        """
        try:
            self.helper.select_dropdown(EworldBrandPageLocators.SELECT_CITY_DROPDOWN, "Mandi")
            self.logger.info('selected city')
        except Exception as e:
            self.logger.error(f'Error occurred while selecting city')
            Screenshot.capture(self.helper.driver, "selecting_city", "error")

    def enter_pincode(self,pin):
        """
            Author Name: Tejesh
            Method Name: enter_pincode
            Method Description: Fetches a pincode from the Excel file and inputs it into
                                the pincode text field.
            Parameters: None
            Return Type: None
        """
        try:
            # pin = read_data(self.excel_path, "Sheet1", 2, 'B')
            self.helper.input_text(EworldBrandPageLocators.PINCODE_INPUT_FIELD, pin)
            self.logger.info(f'pincode: {pin}')
        except Exception as e:
            self.logger.error(f'Error occurred while entering pincode : {e}')
            Screenshot.capture(self.helper.driver, "enter_pincode", "error")

    def click_search_button(self):
        """
            Author Name: Tejesh
            Method Name: click_search_button
            Method Description: Clicks the search button to find stores based on the
                                provided location details.
            Parameters: None
            Return Type: None
        """
        try:
            self.helper.click_on_element(EworldBrandPageLocators.SEARCH_BUTTON)
            self.logger.info('clicked search button')
        except Exception as e:
            self.logger.error(f'Error occurred while clicking search button')
            Screenshot.capture(self.helper.driver, "click_search_button", "error")

    def verify_store_locator_page_url(self):
        """
            Author Name: Tejesh
            Method Name: verify_store_locator_page_url
            Method Description: Compares the current Store Locator page URL with the
                                expected URL defined in the Excel data.
            Parameters: None
            Return Type: None
        """
        try:
            store_locator_page_url = read_data(self.excel_path, "Sheet1", 14, "A")
            store_locator_url = self.helper.driver.current_url
            self.helper.verify_text_match(store_locator_url, store_locator_page_url)
            self.logger.info(f'verified store locator url {store_locator_url}')
        except Exception as e:
            self.logger.error(f'Error occurred while verifying url')
            Screenshot.capture(self.helper.driver, "verify_store_locator_url", "error")

    def store_locator_workflow(self):
        """
            Author Name: Tejesh
            Method Name: store_locator_workflow
            Method Description: Orchestrates the end-to-end workflow for navigating to
                                the store locator and searching for stores.
            Parameters: None
            Return Type: None
        """
        self.scroll_to_footer()
        self.click_e_world_brand_link()
        self.click_store_locator()
        self.select_state()
        self.select_city()
        self.enter_pincode()
        self.click_search_button()
        self.verify_store_locator_page_url()
