from uistore.avon_zap_dk_page_locators import AvonZapDKPageLocators
from pages.home_page import HomePageLocators
from pages.e_world_brand_page import EworldBrandPageLocators
from utilities.web_actions import WebDriverHelper
from utilities.excel_reader import read_data
from utilities.config_reader import read_config
from utilities.screenshot import Screenshot

class AvonZapDKPage :

    def __init__(self, driver, logger):
        """
            Author Name: Tejesh
            Method Name: __init__
            Method Description: Initializes the AvonZapDKPage class with a WebDriver helper
                                and a logger instance for tracking actions.
            Parameters: driver (WebDriver): The Selenium WebDriver instance.
                        logger (Logger): The logger instance for recording execution logs.
            Return Type: None
        """
        self.helper = WebDriverHelper(driver)
        self.logger = logger

    def click_e_world_brand_link(self):
        """
            Author Name: Tejesh
            Method Name: click_e_world_brand_link
            Method Description: Clicks on the 'E-World of Avon' button and switches the
                                driver focus to the newly opened window.
            Parameters: None
            Return Type: None
        """
        try:
            self.helper.click_on_element(EworldBrandPageLocators.E_WORLD_AVON_BUTTON)
            self.logger.info('clicked e-world link')
            self.helper.switch_to_latest_window()
        except Exception as e:
            self.logger.error(f'Error occurred while clicking e-world brand link')
            Screenshot.capture(self.helper.driver, "click_e_world", "error")

    def scroll_to_footer(self):
        """
            Author Name: Tejesh
            Method Name: scroll_to_footer
            Method Description: Uses JavaScript to scroll the page until the 'Cycles by Brand'
                                text in the footer is visible.
            Parameters: None
            Return Type: None
        """
        try:
            self.helper.js_scroll_into_view(HomePageLocators.CYCLES_BY_BRAND_TEXT)
            self.logger.info('scrolled to footer')
        except Exception as e:
            self.logger.error(f"Error occurred while scrolling to footer: {e}")
            Screenshot.capture(self.helper.driver, "footer", "error")

    def scroll_to_useful_links(self):
        """
            Author Name: Tejesh
            Method Name: scroll_to_useful_links
            Method Description: Scrolls to the footer section specifically on the E-world page
                                to access useful links.
            Parameters: None
            Return Type: None
        """
        try:
            self.helper.js_scroll_into_view(AvonZapDKPageLocators.FOOTER)
            self.logger.info('scrolled to footer in e-world page')
        except Exception as e:
            self.logger.error(f'Error occurred while scrolling to useful links')
            Screenshot.capture(self.helper.driver, "scrolling_to_useful_links", "error")

    def click_on_avon_zap_dk(self):
        """
            Author Name: Tejesh
            Method Name: click_on_avon_zap_dk
            Method Description: Locates and clicks the Avon Zap DK link.
            Parameters: None
            Return Type: None
        """
        try:
            self.helper.click_on_element(AvonZapDKPageLocators.AVON_ZAP_DK)
            self.logger.info('clicked on avon zap dk')
        except Exception as e:
            self.logger.error(f"Error occurred while clicking avon zap dk: {e}")
            Screenshot.capture(self.helper.driver, "avon_zap_dk", "error")

    def click_on_enquire_now(self):
        """
            Author Name: Tejesh
            Method Name: click_on_enquire_now
            Method Description: Clicks the 'Enquire Now' button using JavaScript and verifies
                                the action against data retrieved from an Excel sheet.
            Parameters: None
            Return Type: None
        """
        try:
            self.helper.click_with_JS(AvonZapDKPageLocators.ENQUIRE_NOW_BUTTON)
            get_in_touch_text = read_data(read_config("path","excel"),"Sheet1",1,'A')
            self.logger.info(f'verified {get_in_touch_text}')
        except Exception as e :
            self.logger.error(f"Error occurred while clicking on enquire now: {e}")
            Screenshot.capture(self.helper.driver, "click_enquire_now", "error")

    def enquire_now_workflow(self):
        """
            Author Name: Tejesh
            Method Name: enquire_now_workflow
            Method Description: Orchestrates the full sequence of actions to navigate to
                                and trigger the 'Enquire Now' functionality.
            Parameters: None
            Return Type: None
        """
        self.scroll_to_footer()
        self.click_e_world_brand_link()
        self.scroll_to_useful_links()
        self.click_on_avon_zap_dk()
        self.click_on_enquire_now()

    def click_e_cargo_link(self):
        """
            Author Name: Tejesh
            Method Name: click_e_cargo_link
            Method Description: Clicks on the Avon E-Cargo link within the Zap DK section.
            Parameters: None
            Return Type: None
        """
        try:
            self.helper.click_on_element(AvonZapDKPageLocators.AVON_E_CARGO)
            self.logger.info('clicked on E-Cargo')
        except Exception as e:
            self.logger.error(f"Error occurred while clicking on e-cargo link: {e}")
            Screenshot.capture(self.helper.driver, "click_e-cargo_link", "error")

    def verify_e_cargo_url(self):
        """
            Author Name: Tejesh
            Method Name: verify_e_cargo_url
            Method Description: Retrieves the expected E-Cargo URL from Excel and compares
                                it with the current browser URL.
            Parameters: None
            Return Type: None
        """
        try:
            cargo_url = read_data(read_config("path","excel"),"Sheet1",22,'A')
            cargo = self.helper.driver.current_url
            self.helper.verify_text_match(cargo,cargo_url)
            self.logger.info(f'verified {cargo_url}')
        except Exception as e :
            self.logger.error(f'Error while verifying cargo page url')
            Screenshot.capture(self.helper.driver,"verify_cargo","error")

    def e_cargo_now_workflow(self):
        """
            Author Name: Tejesh
            Method Name: e_cargo_now_workflow
            Method Description: Orchestrates the full sequence of actions to navigate to
                                and verify the E-Cargo page URL.
            Parameters: None
            Return Type: None
        """
        self.scroll_to_footer()
        self.click_e_world_brand_link()
        self.scroll_to_useful_links()
        self.click_e_cargo_link()
        self.verify_e_cargo_url()
