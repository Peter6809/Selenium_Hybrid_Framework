from uistore.by_category_footer_section_locators import ByCategoryFooterSectionLocators
from pages.home_page import HomePage, excel_path
from uistore.home_page_locators import HomePageLocators
from utilities.web_actions import WebDriverHelper
from utilities.screenshot import Screenshot
from utilities.config_reader import read_config
from utilities.excel_reader import read_data
from time import sleep

class ByCategoryPage:

    def __init__(self, driver, logger):
        """
            Author Name: Tejesh
            Method Name: __init__
            Method Description: Initializes the ByCategoryPage class with a WebDriver helper
                                and a logger instance for tracking category-based actions.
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
            Method Description: Scrolls the browser window to the footer section where category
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

    def click_roadster_cycle_link(self):
        """
            Author Name: Tejesh
            Method Name: click_roadster_cycle_link
            Method Description: Clicks on the Roadster Cycles category link in the footer.
            Parameters: None
            Return Type: None
        """
        try:
            self.helper.click_on_element(ByCategoryFooterSectionLocators.ROADSTER_CYCLES_BUTTON)
            self.logger.info('clicked roadster cycle link')
        except Exception as e:
            self.logger.error(f'Error occurred while clicking roadster cycle link: {e}')
            Screenshot.capture(self.helper.driver,"click_raodster_cycle","error")

    def click_price_filter(self):
        """
            Author Name: Tejesh
            Method Name: click_price_filter
            Method Description: Applies the first available price filter option on the product listing page.
            Parameters: None
            Return Type: None
        """
        try:
            self.helper.click_on_element(ByCategoryFooterSectionLocators.PRICE_FILTER_FIRST_OPTION_BUTTON)
            self.logger.info('applied price filter')
        except Exception as e:
            self.logger.error(f'Error occurred while applying price filter: {e}')
            Screenshot.capture(self.helper.driver, "price_filter", "error")

    def click_first_product_on_roadster_section(self):
        """
            Author Name: Tejesh
            Method Name: click_first_product_on_roadster_section
            Method Description: Clicks on the first product displayed in the Roadster Cycles section.
            Parameters: None
            Return Type: None
        """
        try:
            self.helper.click_on_element(ByCategoryFooterSectionLocators.FIRST_PRODUCT_IN_ROADSTER_CYCLES)
            self.logger.info('clicked first product on roadster section')
        except Exception as e:
            self.logger.error(f'Error occurred while clicking first product on roadster section: {e}')
            Screenshot.capture(self.helper.driver, "click_first_product_roadster", "error")

    def verify_first_product_in_roadster_section(self):
        """
            Author Name: Tejesh
            Method Name: verify_first_product_in_roadster_section
            Method Description: Compares the heading text of the first roadster product with
                                the expected value from the Excel data sheet.
            Parameters: None
            Return Type: None
        """
        try:
            first_product_heading_text = read_data(excel_path,"Sheet1",10,'A')
            first_product_heading = self.helper.driver.find_element(*ByCategoryFooterSectionLocators.FIRST_PRODUCT_HEADING)
            self.helper.verify_text_match(first_product_heading.text,first_product_heading_text)
            self.logger.info('verified first product heading')
        except Exception as e:
            self.logger.error(f'Error occurred while verify first product heading on roadster cycle: {e}')
            Screenshot.capture(self.helper.driver, "verify_first_product_heading_roadster", "error")

    def verify_first_product_heading_in_roadster_section_workflow(self):
        """
            Author Name: Tejesh
            Method Name: verify_first_product_heading_in_roadster_section_workflow
            Method Description: Orchestrates the flow from footer navigation to roadster product verification.
            Parameters: None
            Return Type: None
        """
        self.scroll_to_footer()
        self.click_roadster_cycle_link()
        self.click_price_filter()
        self.click_first_product_on_roadster_section()
        self.verify_first_product_in_roadster_section()

    def click_on_mtb_geared_cycle_section(self):
        """
            Author Name: Tejesh
            Method Name: click_on_mtb_geared_cycle_section
            Method Description: Navigates to the MTB Geared Cycles section from the category footer.
            Parameters: None
            Return Type: None
        """
        try:
            self.helper.click_on_element(ByCategoryFooterSectionLocators.MTB_GEARED_BUTTON)
            self.logger.info('clicked mtb geared')
        except Exception as e:
            self.logger.error(f'Error occurred while clicking mtb geared cycle: {e}')
            Screenshot.capture(self.helper.driver, "click_mtb_geared", "error")

    def click_on_blogs_button(self):
        """
            Author Name: Tejesh
            Method Name: click_on_blogs_button
            Method Description: Clicks on the Blogs link located in the footer section.
            Parameters: None
            Return Type: None
        """
        try:
            self.helper.click_on_element(ByCategoryFooterSectionLocators.BLOGS_LINK)
            self.logger.info('clicked blogs')
        except Exception as e:
            self.logger.error(f'Error occurred while clicking on blogs: {e}')
            Screenshot.capture(self.helper.driver, "click_blogs", "error")

    def verify_blogs_heading(self):
        """
            Author Name: Tejesh
            Method Name: verify_blogs_heading
            Method Description: Verifies the Blogs page heading against the expected text from Excel.
            Parameters: None
            Return Type: None
        """
        try:
            blogs_heading_text = read_data(excel_path,"Sheet1",11,'A')
            blogs_heading = self.helper.driver.find_element(*ByCategoryFooterSectionLocators.BLOGS_HEADING)
            self.helper.verify_text_match(blogs_heading.text,blogs_heading_text)
            self.logger.info(f'verified {blogs_heading.text}')
        except Exception as e :
            self.logger.error(f'Error occurred while verifying blogs heading: {e}')
            Screenshot.capture(self.helper.driver, "verify_blogs_heading", "error")

    def blogs_workflow(self):
        """
            Author Name: Tejesh
            Method Name: blogs_workflow
            Method Description: Executes the end-to-end flow to navigate to the blogs section and verify content.
            Parameters: None
            Return Type: None
        """
        self.scroll_to_footer()
        self.click_on_mtb_geared_cycle_section()
        self.scroll_to_footer()
        self.click_on_blogs_button()
        self.verify_blogs_heading()

    def click_fat_bike(self):
        """
            Author Name: Tejesh
            Method Name: click_fat_bike
            Method Description: Clicks the Fat Bikes category link in the footer.
            Parameters: None
            Return Type: None
        """
        try:
            self.helper.click_on_element(ByCategoryFooterSectionLocators.FAT_BIKES_LINK)
            self.logger.info('clicked fat bikes')
        except Exception as e:
            self.logger.error(f'Error occurred while clicking on fat bikes: {e}')
            Screenshot.capture(self.helper.driver, "click_fat_bikes", "error")

    def click_colour_filter(self):
        """
            Author Name: Tejesh
            Method Name: click_colour_filter
            Method Description: Declines cookies and applies a specific color filter to the product list.
            Parameters: None
            Return Type: None
        """
        try:
            self.helper.click_on_element(ByCategoryFooterSectionLocators.COOKIES_DECLINE_BUTTON)
            self.helper.click_on_element(ByCategoryFooterSectionLocators.COLOR_FILTER_BUTTON)
            self.helper.click_on_element(ByCategoryFooterSectionLocators.COLOR_OPTION)
            self.logger.info('clicked colour filter option')
        except Exception as e:
            self.logger.error(f'Error occurred while clicking on colour filters: {e}')
            Screenshot.capture(self.helper.driver, "click_colour_filters", "error")

    def click_first_product_colour_filter(self):
        """
            Author Name: Tejesh
            Method Name: click_first_product_colour_filter
            Method Description: Clicks on a filtered product and verifies the resulting URL from Excel.
            Parameters: None
            Return Type: None
        """
        try:
            fat_bike_url = read_data(excel_path,"Sheet1",12,'A')
            self.helper.click_with_JS(ByCategoryFooterSectionLocators.PRODUCT_CONTAINER)
            url = self.helper.driver.current_url
            self.helper.verify_text_match(url,fat_bike_url)
            self.logger.info(f'verified {url}')
        except Exception as e:
            self.logger.error(f'Error occurred while verifying url: {e}')
            Screenshot.capture(self.helper.driver, "verify_url", "error")

    def product_colour_filter_workflow(self):
        """
            Author Name: Tejesh
            Method Name: product_colour_filter_workflow
            Method Description: Orchestrates the Fat Bike color filter navigation and verification.
            Parameters: None
            Return Type: None
        """
        self.scroll_to_footer()
        self.click_fat_bike()
        self.click_colour_filter()
        self.click_first_product_colour_filter()

    def click_kids_cycles(self):
        """
            Author Name: Tejesh
            Method Name: click_kids_cycles
            Method Description: Navigates to the Kids Cycles category from the footer.
            Parameters: None
            Return Type: None
        """
        try:
            self.helper.click_on_element(ByCategoryFooterSectionLocators.KIDS_CYCLES_LINKS)
            self.logger.info('clicked kids cycles')
        except Exception as e:
            self.logger.error(f'Error occurred while clicking kids cycles: {e}')
            Screenshot.capture(self.helper.driver, "click_kids_cycles", "error")

    def click_sort_menu(self):
        """
            Author Name: Tejesh
            Method Name: click_sort_menu
            Method Description: Opens the sort menu and selects a sorting option.
            Parameters: None
            Return Type: None
        """
        try:
            self.helper.click_on_element(ByCategoryFooterSectionLocators.SORT_MENU)
            self.helper.click_on_element(ByCategoryFooterSectionLocators.SORT_OPTION)
            self.logger.info('applied sort options')
        except Exception as e:
            self.logger.error(f'Error occurred while sort menu: {e}')
            Screenshot.capture(self.helper.driver, "click_sort_menu", "error")

    def verify_kids_cycles_url(self):
        """
            Author Name: Tejesh
            Method Name: verify_kids_cycles_url
            Method Description: Verifies the current URL of the Kids Cycles page against Excel records.
            Parameters: None
            Return Type: None
        """
        try:
            kids_url_text = read_data(excel_path,"Sheet1",'13','A')
            kids_url = self.helper.driver.current_url
            self.helper.verify_text_match(kids_url,kids_url_text)
            self.logger.info(f'verified {kids_url}')
        except Exception as e:
            self.logger.error(f'Error occurred while verifying kids cycles url: {e}')
            Screenshot.capture(self.helper.driver, "verify_kids_cycles_url", "error")

    def kids_cycles_workflow(self):
        """
            Author Name: Tejesh
            Method Name: kids_cycles_workflow
            Method Description: Orchestrates the Kids Cycles navigation, sorting, and URL verification.
            Parameters: None
            Return Type: None
        """
        self.scroll_to_footer()
        self.click_kids_cycles()
        self.click_sort_menu()
        self.verify_kids_cycles_url()
