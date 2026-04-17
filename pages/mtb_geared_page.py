from uistore.home_page_locators import HomePageLocators
from uistore.mtb_geared_page_locators import MTBgearedCyclesPageLocators
from utilities.web_actions import WebDriverHelper
from utilities.excel_reader import read_data
from utilities.config_reader import read_config
from utilities.screenshot import Screenshot
from utilities.highlight_screenshot import HighlightScreenshot

excel_path = read_config("path","excel")

class MTBgearedPage :

    def __init__(self, driver, logger):
        """
            Author Name: Tejesh
            Method Name: __init__
            Method Description: Initializes the MTBgearedPage class with a WebDriver helper
                                and a logger instance for tracking MTB-related actions.
            Parameters: driver (WebDriver): The Selenium WebDriver instance.
                        logger (Logger): The logger instance for recording execution logs.
            Return Type: None
        """
        self.helper = WebDriverHelper(driver)
        self.logger = logger

    def scroll_to_footer(self):
        """
            Author Name: Tejesh
            Method Name: scroll_to_footer
            Method Description: Scrolls the browser window to the footer section using
                                JavaScript to bring category links into view.
            Parameters: None
            Return Type: None
        """
        try:
            self.helper.js_scroll_into_view(HomePageLocators.CYCLES_BY_BRAND_TEXT)
            self.logger.info('scrolled to footer')
        except Exception as e :
            self.logger.error(f"Error occurred while scrolling to footer: {e}")
            Screenshot.capture(self.helper.driver,"footer","error")

    def click_mtb_geared_cycle_link(self):
        """
            Author Name: Tejesh
            Method Name: click_mtb_geared_cycle_link
            Method Description: Highlights and clicks on the MTB Geared Cycles category link
                                located in the footer section.
            Parameters: None
            Return Type: None
        """
        try:
            HighlightScreenshot.highlight_screenshot(self.helper.driver,MTBgearedCyclesPageLocators.MTB_GEARED_BUTTON,"mtb_geared")
            self.helper.click_on_element(MTBgearedCyclesPageLocators.MTB_GEARED_BUTTON)
            self.logger.info('clicked mtb geared')
        except Exception as e:
            self.logger.error(f'Error occurred while clicking mtb geared cycles: {e}')
            Screenshot.capture(self.helper.driver,"click_mtb_geared","error")

    def click_first_mtb_geared_product(self):
        """
            Author Name: Tejesh
            Method Name: click_first_mtb_geared_product
            Method Description: Uses JavaScript to click on the first product displayed in the
                                MTB Geared Cycles listing.
            Parameters: None
            Return Type: None
        """
        try:
            self.helper.click_with_JS(MTBgearedCyclesPageLocators.FIRST_PRODUCT_IN_MTB_GEARED_CYCLE)
            self.logger.info('clicked first product in mtb geared cycles')
        except Exception as e:
            self.logger.error(f'Error occurred while clicking first product mtb geared cycles: {e}')
            Screenshot.capture(self.helper.driver, "click_first_product_mtb_geared", "error")

    def enter_coupon_value(self,coupon_code):
        """
            Author Name: Tejesh
            Method Name: enter_coupon_value
            Method Description: Reads a coupon code from the Excel data file and inputs it
                                into the coupon code field.
            Parameters: None
            Return Type: None
        """
        try:
            # coupon_code = read_data(excel_path,"Sheet1",17,1)
            self.logger.info(f'{coupon_code}')
            self.helper.click_on_element(MTBgearedCyclesPageLocators.COUPON_CODE_INPUT_FIELD)
            self.helper.input_text(MTBgearedCyclesPageLocators.COUPON_CODE_INPUT_FIELD,coupon_code)
            self.logger.info(f'coupon code entered: {coupon_code}')
        except Exception as e :
            self.logger.error(f'Error occurred while entering coupon value: {e}')
            Screenshot.capture(self.helper.driver, "enter_coupon_value", "error")

    def click_coupon_apply_button(self):
        """
            Author Name: Tejesh
            Method Name: click_coupon_apply_button
            Method Description: Clicks the 'Apply Coupon' button to process the entered coupon code.
            Parameters: None
            Return Type: None
        """
        try:
            self.helper.click_with_JS(MTBgearedCyclesPageLocators.APPLY_COUPON_BUTTON)
            self.logger.info(f'clicked apply buton')
        except Exception as e:
            self.logger.error(f'Error occurred while clicking coupon apply button: {e}')
            Screenshot.capture(self.helper.driver, "coupon_apply", "error")

    def verify_coupon_error_message(self):
        """
            Author Name: Tejesh
            Method Name: verify_coupon_error_message
            Method Description: Validates that the error message displayed for an invalid coupon
                                matches the expected text in the Excel data.
            Parameters: None
            Return Type: None
        """
        try:
            coupon_error_message_text = read_data(read_config("path","excel"),"Sheet1",16,'A')
            error_message = self.helper.driver.find_element(*MTBgearedCyclesPageLocators.COUPON_ERROR_MESSAGE_CONTAINER)
            self.helper.verify_text_match(error_message.text,coupon_error_message_text)
            self.logger.info(f'verified coupon error message {coupon_error_message_text}')
        except Exception as e:
            self.logger.error(f'Error occurred while verifying coupon error message: {e}')
            Screenshot.capture(self.helper.driver, "verify_coupon_error_message", "error")

    def verify_coupon_error_message_workflow(self):
        """
            Author Name: Tejesh
            Method Name: verify_coupon_error_message_workflow
            Method Description: Orchestrates the complete flow from navigating to MTB geared
                                cycles to verifying the coupon error message.
            Parameters: None
            Return Type: None
        """
        self.scroll_to_footer()
        self.click_mtb_geared_cycle_link()
        self.click_first_mtb_geared_product()
        self.enter_coupon_value()
        self.click_coupon_apply_button()
        self.verify_coupon_error_message()
