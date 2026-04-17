from uistore.home_page_locators import HomePageLocators
from uistore.electric_cycles_page_locators import ElectricCyclesPageLocators
from utilities.web_actions import WebDriverHelper
from utilities.excel_reader import read_data
from utilities.config_reader import read_config
from utilities.screenshot import Screenshot

class ElectricCyclesPage :

    def __init__(self, driver, logger):
        """
            Author Name: Tejesh
            Method Name: __init__
            Method Description: Initializes the ElectricCyclesPage class with a WebDriver helper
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
            Method Description: Scrolls the browser view to the footer section to access
                                category links.
            Parameters: None
            Return Type: None
        """
        try:
            self.helper.js_scroll_into_view(HomePageLocators.CYCLES_BY_BRAND_TEXT)
            self.logger.info('scrolled to footer')
        except Exception as e :
            self.logger.error(f"Error occurred while scrolling to footer: {e}")
            Screenshot.capture(self.helper.driver,"footer","error")

    def click_on_electric_cycles_link(self):
        """
            Author Name: Tejesh
            Method Name: click_on_electric_cycles_link
            Method Description: Locates and clicks the Electric Cycles category link.
            Parameters: None
            Return Type: None
        """
        try:
            self.helper.click_on_element(ElectricCyclesPageLocators.ELECTRIC_CYCLES_LINK)
            self.logger.info('click on electric cycle link')
        except Exception as e:
            self.logger.info(f'Error occurred while clicking electric cycles link')
            Screenshot.capture(self.helper.driver,"click_electric","error")

    def click_on_height_filter_menu(self):
        """
            Author Name: Tejesh
            Method Name: click_on_height_filter_menu
            Method Description: Opens the height filter menu using JavaScript and selects
                                a specific height option.
            Parameters: None
            Return Type: None
        """
        try:
            self.helper.click_with_JS(ElectricCyclesPageLocators.HEIGHTS_FILTER_MENU)
            self.helper.click_with_JS(ElectricCyclesPageLocators.HEIGHT_FILTER_OPTION)
            self.logger.info('clicked height filter')
        except Exception as e:
            self.logger.info(f'Error occurred while clicking height filter menu')
            Screenshot.capture(self.helper.driver, "click_height_filter_menu", "error")

    def click_on_age_filter_menu(self):
        """
            Author Name: Tejesh
            Method Name: click_on_age_filter_menu
            Method Description: Opens the age filter menu using JavaScript and selects
                                a specific age range option.
            Parameters: None
            Return Type: None
        """
        try:
            self.helper.click_with_JS(ElectricCyclesPageLocators.AGE_FILTER_MENU)
            self.helper.click_with_JS(ElectricCyclesPageLocators.AGE_FILTER_OPTION)
            self.logger.info('clicked age filter')
        except Exception as e:
            self.logger.info(f'Error occurred while clicking age filter menu')
            Screenshot.capture(self.helper.driver, "click_age_filter", "error")

    def click_on_size_filter_menu(self):
        """
            Author Name: Tejesh
            Method Name: click_on_size_filter_menu
            Method Description: Opens the size filter menu using JavaScript and selects
                                a specific cycle size option.
            Parameters: None
            Return Type: None
        """
        try:
            self.helper.click_with_JS(ElectricCyclesPageLocators.SIZE_FILTER_MENU)
            self.helper.click_with_JS(ElectricCyclesPageLocators.SIZE_FILTER_OPTION)
            self.logger.info('clicked size filter menu')
        except Exception as e:
            self.logger.error(f'Error occurred while clicking size filter: {e}')
            Screenshot.capture(self.helper.driver,"click_size_filter","error")

    def click_on_first_product(self):
        """
            Author Name: Tejesh
            Method Name: click_on_first_product
            Method Description: Clicks on the first product displayed in the filtered
                                Electric Cycles list using JavaScript.
            Parameters: None
            Return Type: None
        """
        try:
            self.helper.click_with_JS(ElectricCyclesPageLocators.FIRST_PRODUCT_CONTAINER)
            self.logger.info('clicked on first product in electric page')
        except Exception as e:
            self.logger.error(f'Error occurred while clicking first product: {e}')
            Screenshot.capture(self.helper.driver,"click_first_product_electric","error")

    def verify_first_product_url(self):
        """
            Author Name: Tejesh
            Method Name: verify_first_product_url
            Method Description: Compares the current URL of the selected electric cycle with
                                the expected URL retrieved from the Excel data file.
            Parameters: None
            Return Type: None
        """
        try:
            first_product_url = read_data(read_config("path","excel"),"Sheet1",19,'A')
            url = self.helper.driver.current_url
            self.helper.verify_text_match(url,first_product_url)
            self.logger.info(f'verified first product url {first_product_url}')
        except Exception as e:
            self.logger.error(f'Error occurred while clicking first product: {e}')
            Screenshot.capture(self.helper.driver,"click_first_product",'error')

    def verify_multi_filter_workflow(self):
        """
            Author Name: Tejesh
            Method Name: verify_multi_filter_workflow
            Method Description: Orchestrates the multi-filter workflow including navigation,
                                applying height/size filters, and verifying the product URL.
            Parameters: None
            Return Type: None
        """
        self.scroll_to_footer()
        self.click_on_electric_cycles_link()
        self.click_on_height_filter_menu()
        self.click_on_size_filter_menu()
        self.click_on_first_product()
        self.verify_first_product_url()
