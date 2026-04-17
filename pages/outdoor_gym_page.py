from uistore.outdoor_gym_page_locators import OutdoorGymPageLocators
from uistore.home_page_locators import HomePageLocators
from utilities.web_actions import WebDriverHelper
from utilities.excel_reader import read_data
from utilities.config_reader import read_config
from utilities.screenshot import Screenshot

class OutDoorGymPage :

    def __init__(self, driver, logger):
        """
            Author Name: Tejesh
            Method Name: __init__
            Method Description: Initializes the OutDoorGymPage class with a WebDriver helper
                                and a logger instance for execution tracking.
            Parameters: driver (WebDriver): The Selenium WebDriver instance.
                        logger (Logger): The logger instance for recording logs.
            Return Type: None
        """
        self.helper = WebDriverHelper(driver)
        self.logger = logger

    def scroll_to_footer(self):
        """
            Author Name: Tejesh
            Method Name: scroll_to_footer
            Method Description: Scrolls the browser view to the footer section where category
                                links are located.
            Parameters: None
            Return Type: None
        """
        try:
            self.helper.js_scroll_into_view(HomePageLocators.CYCLES_BY_BRAND_TEXT)
            self.logger.info('scrolled to footer')
        except Exception as e :
            self.logger.error(f"Error occurred while scrolling to footer: {e}")
            Screenshot.capture(self.helper.driver,"footer","error")

    def click_on_avon_fitness_machines_link(self):
        """
            Author Name: Tejesh
            Method Name: click_on_avon_fitness_machines_link
            Method Description: Clicks on the fitness machines link, switches to the new window,
                                and handles initial popups.
            Parameters: None
            Return Type: None
        """
        try:
            self.helper.click_on_element(HomePageLocators.AVON_FITNESS_MACHINES_LINK)
            self.helper.switch_to_latest_window()
            self.helper.click_on_element(HomePageLocators.CLOSE_BUTTON)
            self.logger.info('clicked avon fitness machines')
        except Exception as e:
            self.logger.error(f'Error occurred while clicking avon fitness machine link: {e}')
            Screenshot.capture(self.helper.driver, "clicking_on_avon_fitness_link", "error")

    def scroll_to_quick_links_section(self):
        """
            Author Name: Tejesh
            Method Name: scroll_to_quick_links_section
            Method Description: Uses JavaScript to scroll into the view of the Quick Links
                                button on the page.
            Parameters: None
            Return Type: None
        """
        try:
            self.helper.js_scroll_into_view(OutdoorGymPageLocators.QUICK_LINKS_BUTTON)
            self.logger.info('scrolled to quick link')
        except Exception as e:
            self.logger.error(f'Error occurred while scrolling to quick lonks: {e}')
            Screenshot.capture(self.helper.driver,"scroll_to_quick_links","error")

    def click_about_us_link(self):
        """
            Author Name: Tejesh
            Method Name: click_about_us_link
            Method Description: Locates and clicks the 'About Us' link within the
                                quick links or footer section.
            Parameters: None
            Return Type: None
        """
        try:
            self.helper.click_on_element(OutdoorGymPageLocators.ABOUT_US_LINK)
            self.logger.info('clicked about us link')
        except Exception as e:
            self.logger.error(f'Error occurred while scrolling to quick lonks: {e}')
            Screenshot.capture(self.helper.driver, "scroll_to_quick_links", "error")

    def verify_about_us_heading(self):
        """
            Author Name: Tejesh
            Method Name: verify_about_us_heading
            Method Description: Verifies that the 'About Us' page heading matches the
                                expected text retrieved from the Excel data sheet.
            Parameters: None
            Return Type: None
        """
        try:
            about_us_heading = read_data(read_config("path","excel"),"Sheet1",23,'A')
            about_us = self.helper.driver.find_element(*OutdoorGymPageLocators.ABOUT_US_HEADING)
            self.helper.verify_text_match(about_us.text,about_us_heading)
            self.logger.info(f'verified {about_us_heading}')
        except Exception as e:
            self.logger.error(f'Error occurred while verifying about us heading: {e}')
            Screenshot.capture(self.helper.driver, "verify_about_heading", "error")

    def outdoor_gym_workflow(self):
        """
            Author Name: Tejesh
            Method Name: outdoor_gym_workflow
            Method Description: Executes the end-to-end workflow to navigate to the
                                Outdoor Gym section and verify the About Us content.
            Parameters: None
            Return Type: None
        """
        self.scroll_to_footer()
        self.click_on_avon_fitness_machines_link()
        self.click_about_us_link()
        self.scroll_to_quick_links_section()
        self.click_about_us_link()
        self.verify_about_us_heading()
