from uistore.home_page_locators import HomePageLocators
from utilities.web_actions import WebDriverHelper
from utilities.config_reader import read_config
from utilities.excel_reader import read_data
from utilities.screenshot import Screenshot
from utilities.highlight_screenshot import HighlightScreenshot
from time import sleep

excel_path = read_config("path","excel")

class HomePage:

    def __init__(self, driver, logger):
        """
            Author Name: Tejesh
            Method Name: __init__
            Method Description: Initializes the HomePage class with a WebDriver helper
                                and a logger instance for tracking homepage-specific actions.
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
            Method Description: Uses JavaScript to scroll the browser view until the 'Cycles by Brand'
                                section in the footer is visible.
            Parameters: None
            Return Type: None
        """
        try:
            self.helper.js_scroll_into_view(HomePageLocators.CYCLES_BY_BRAND_TEXT)
            self.logger.info('scrolled to footer')
        except Exception as e:
            self.logger.error(f"Error occurred while scrolling to footer: {e}")
            Screenshot.capture(self.helper.driver, "footer", "error")

    def count_brand_links(self):
        """
            Author Name: Tejesh
            Method Name: count_brand_links
            Method Description: Identifies and counts the total number of brand links available
                                in the footer section.
            Parameters: None
            Return Type: None
        """
        try:
            count = self.helper.get_elements_by_xpath(HomePageLocators.BRAND_LINKS)
            self.logger.info(f'No of Brand Links: {count}')
        except Exception as e:
            self.logger.error(f'Error occurred while counting brand links: {e}')

    def verify_cycles_by_brand_heading(self):
        """
            Author Name: Tejesh
            Method Name: verify_cycles_by_brand_heading
            Method Description: Compares the 'Cycles by Brand' heading text on the page with
                                 the expected value stored in the Excel data sheet.
            Parameters: None
            Return Type: None
        """
        try:
            brand_heading_text = read_data(excel_path, "Sheet1", 2, 'A')
            cycles_by_brand_heading = self.helper.driver.find_element(*HomePageLocators.CYCLES_BY_BRAND_TEXT)
            self.helper.verify_text_match(cycles_by_brand_heading.text, brand_heading_text)
            self.logger.info(f'verified {cycles_by_brand_heading.text}')
        except Exception as e:
            self.logger.error(f'Error occurred while verifying cycle by brand heading')
            Screenshot.capture(self.helper.driver, "cycles_by_brand_heading", "error")

    def click_on_avon_cycle_link(self):
        """
            Author Name: Tejesh
            Method Name: click_on_avon_cycle_link
            Method Description: Scrolls to the footer and clicks on the specific Avon brand cycle link.
            Parameters: None
            Return Type: None
        """
        try:
            self.scroll_to_footer()
            self.helper.click_on_element(HomePageLocators.AVON_BRAND_LINK)
            self.logger.info('clicked on avon cycle link')
        except Exception as e:
            self.logger.error(f'Error while clicking on avon cycles link')
            Screenshot.capture(self.helper.driver, "click_on_avon_cycle_link", "error")

    def click_on_sort_menu(self):
        """
            Author Name: Tejesh
            Method Name: click_on_sort_menu
            Method Description: Opens the sort dropdown menu and selects the 'Price: Low to High'
                                (ascending) sorting option.
            Parameters: None
            Return Type: None
        """
        try:
            self.helper.click_on_element(HomePageLocators.SORT_DROPDOWN_MENU)
            self.helper.click_on_element(HomePageLocators.PRICE_ASCENDING_OPTION)
            self.logger.info('clicked price ascending sort option')
        except Exception as e:
            self.logger.error(f'Error occurred while clicking sort menu: {e}')
            Screenshot.capture(self.helper.driver, "click_on_sort", "error")

    def click_first_product_in_avon_brand(self):
        """
            Author Name: Tejesh
            Method Name: click_first_product_in_avon_brand
            Method Description: Clicks the 'Buy Now' button for the first product listed
                                under the Avon brand category.
            Parameters: None
            Return Type: None
        """
        try:
            self.helper.click_with_JS(HomePageLocators.BUY_NOW_BUTTON)
            self.logger.info('clicked buy now for first product')
        except Exception as e:
            self.logger.error(f'Error occurred while clicking first product: {e}')
            Screenshot.capture(self.helper.driver, "click_on_first_product_in_avon_page", "error")

    def verify_select_address_heading(self):
        """
            Author Name: Tejesh
            Method Name: verify_select_address_heading
            Method Description: Validates that the 'Select Address' heading is displayed correctly
                                on the checkout/address page against Excel data.
            Parameters: None
            Return Type: None
        """
        try:
            select_address_heading_text = read_data(excel_path, "Sheet1", 3, 'A')
            select_address_heading = self.helper.driver.find_element(*HomePageLocators.SELECT_ADDRESS_HEADING)
            self.helper.verify_text_match(select_address_heading.text, select_address_heading_text)
            self.logger.info(f'verified {select_address_heading.text}')
        except Exception as e:
            self.logger.error(f'Error occurred while verifying select address heading: {e}')
            Screenshot.capture(self.helper.driver, "verify_select_address_heading", "error")

    def click_first_product_on_avon_brand(self):
        """
            Author Name: Tejesh
            Method Name: click_first_product_on_avon_brand
            Method Description: Orchestrates the full workflow from footer navigation to clicking
                                a product and verifying the address selection page.
            Parameters: None
            Return Type: None
        """
        self.scroll_to_footer()
        self.click_on_avon_cycle_link()
        self.click_on_sort_menu()
        self.click_first_product_in_avon_brand()
        self.verify_select_address_heading()

    def click_on_cyclux_brand_link(self):
        """
            Author Name: Tejesh
            Method Name: click_on_cyclux_brand_link
            Method Description: Clicks on the Cyclux brand link and then scrolls to ensure the
                                Avon Fitness Machines link is in view.
            Parameters: None
            Return Type: None
        """
        try:
            self.helper.click_on_element(HomePageLocators.CYCLUX_BRAND_LINK)
            self.logger.info('clicked cyclux brand link')
            self.helper.js_scroll_into_view(HomePageLocators.AVON_FITNESS_MACHINES_LINK)
        except Exception as e:
            self.logger.error(f'Error occurred while clicking cyclux link: {e}')
            Screenshot.capture(self.helper.driver, "clicking_on_cyclux_link", "error")

    def click_on_avon_fitness_machines_link(self):
        """
            Author Name: Tejesh
            Method Name: click_on_avon_fitness_machines_link
            Method Description: Clicks on the Avon Fitness Machines link and switches the
                                WebDriver focus to the newly opened window.
            Parameters: None
            Return Type: None
        """
        try:
            self.helper.click_on_element(HomePageLocators.AVON_FITNESS_MACHINES_LINK)
            self.logger.info('clicked avon fitness machines')
            self.helper.switch_to_latest_window()
        except Exception as e:
            self.logger.error(f'Error occurred while clicking avon fitness machine link: {e}')
            Screenshot.capture(self.helper.driver, "clicking_on_avon_fitness_link", "error")

    def hover_on_domestic_gym(self):
        """
            Author Name: Tejesh
            Method Name: hover_on_domestic_gym
            Method Description: Closes initial popups and performs hover actions on the Domestic Gym
                                and Cardio Line menu items to reveal sub-menus.
            Parameters: None
            Return Type: None
        """
        try:
            self.helper.click_on_element(HomePageLocators.CLOSE_BUTTON)
            self.helper.hover_over_element(HomePageLocators.DOMESTIC_GYM_BUTTON)
            self.helper.hover_over_element(HomePageLocators.CARDIO_LINE_BUTTON)
            self.logger.info('hovered on domestic gym and cardio line')
        except Exception as e:
            self.logger.error(f'Error occurred while hover on domestic gym: {e}')
            Screenshot.capture(self.helper.driver, "hover_on_domestic_gym", "error")

    def click_on_treadmill(self):
        """
            Author Name: Tejesh
            Method Name: click_on_treadmill
            Method Description: Clicks on the Treadmills button within the gym equipment category.
            Parameters: None
            Return Type: None
        """
        try:
            self.helper.click_on_element(HomePageLocators.TREADMILLS_BUTTON)
            self.logger.info('clicked on treadmill')
        except Exception as e:
            self.logger.error(f'Error occurred while clicking on treadmill: {e}')
            Screenshot.capture(self.helper.driver, "click_treadmill", "error")

    def verify_treadmill_heading(self):
        """
            Author Name: Tejesh
            Method Name: verify_treadmill_heading
            Method Description: Validates the Treadmill page heading text against the expected
                                value retrieved from the Excel data file.
            Parameters: None
            Return Type: None
        """
        try:
            treadmill_heading_text = read_data(excel_path, "Sheet1", 4, "A")
            treadmill_heading = self.helper.driver.find_element(*HomePageLocators.TREADMILLS_HEADING)
            self.helper.verify_text_match(treadmill_heading.text, treadmill_heading_text)
            self.logger.info('verified treadmill heading')
        except Exception as e:
            self.logger.error(f'Error occurred while verifying treadmill heading: {e}')
            Screenshot.capture(self.helper.driver, "verify_treadmill_heading", "error")

    def treadmill_workflow(self):
        """
            Author Name: Tejesh
            Method Name: treadmill_workflow
            Method Description: Orchestrates the end-to-end flow from the home footer to
                                verifying the treadmill section heading.
            Parameters: None
            Return Type: None
        """
        self.scroll_to_footer()
        self.click_on_cyclux_brand_link()
        self.click_on_avon_fitness_machines_link()
        self.hover_on_domestic_gym()
        self.click_on_treadmill()
        self.verify_treadmill_heading()

    def back_from_treadmill(self):
        """
            Author Name: Tejesh
            Method Name: back_from_treadmill
            Method Description: Executes the treadmill workflow, navigates back, and verifies
                                the redirection to the Avon Fitness URL.
            Parameters: None
            Return Type: None
        """
        # self.treadmill_workflow()
        self.helper.driver.back()
        current_url = self.helper.driver.current_url
        avon_fitness_url = read_data(excel_path, "Sheet1", 5, 'A')
        self.helper.verify_text_match(current_url, avon_fitness_url)
        self.logger.info(f'verified {current_url}')

    def back_from_treadmill_workflow(self):
        """
            Author Name: Tejesh
            Method Name: back_from_treadmill_workflow
            Method Description: Wrapper method to initiate the 'back from treadmill' validation sequence.
            Parameters: None
            Return Type: None
        """
        self.back_from_treadmill()

    def click_on_e_world_of_avon(self):
        """
            Author Name: Tejesh
            Method Name: click_on_e_world_of_avon
            Method Description: Clicks the E-World of Avon link and switches focus to the
                                newly opened browser window.
            Parameters: None
            Return Type: None
        """
        try:
            self.helper.click_on_element(HomePageLocators.E_WORLD_OF_AVON_BUTTON)
            self.logger.info('clicked on e-world of avon link')
            self.helper.switch_to_latest_window()
        except Exception as e:
            self.logger.error(f'Error occurred while clicking on e-world: {e}')
            Screenshot.capture(self.helper.driver, "click_e-world", "error")

    def verify_e_world_page_url(self):
        """
            Author Name: Tejesh
            Method Name: verify_e_world_page_url
            Method Description: Verifies the current URL of the E-World page against the
                                expected URL defined in the Excel data.
            Parameters: None
            Return Type: None
        """
        try:
            e_world_url = self.helper.driver.current_url
            eworld_url = read_data(excel_path, "Sheet1", 6, 'A')
            self.helper.verify_text_match(e_world_url, eworld_url)
            self.logger.info('verified e-world page url')
        except Exception as e:
            self.logger.error(f'Error occurred while verifying e-world page url: {e}')
            Screenshot.capture(self.helper.driver, "verify_e-world_url", "error")

    def click_email_icon(self):
        """
            Author Name: Tejesh
            Method Name: click_email_icon
            Method Description: Locates and clicks the email icon on the current page.
            Parameters: None
            Return Type: None
        """
        try:
            self.helper.click_on_element(HomePageLocators.EMAIL_BUTTON)
        except Exception as e:
            self.logger.error(f'Error occurred while clicking email icon: {e}')
            Screenshot.capture(self.helper.driver, "click_email_icon", "error")

    def e_world_workflow(self):
        """
            Author Name: Tejesh
            Method Name: e_world_workflow
            Method Description: Orchestrates the workflow for navigating to the E-World section,
                                verifying its URL, and interacting with the email icon.
            Parameters: None
            Return Type: None
        """
        self.scroll_to_footer()
        self.click_on_e_world_of_avon()
        self.verify_e_world_page_url()
        self.click_email_icon()

    def click_on_cyclelec_link(self):
        """
            Author Name: Tejesh
            Method Name: click_on_cyclelec_link
            Method Description: Finds and clicks the Cyclelec brand link.
            Parameters: None
            Return Type: None
        """
        try:
            self.helper.click_on_element(HomePageLocators.CYCLELEC_BRAND_LINK)
            self.logger.info('clicked cyclelec link')
        except Exception as e:
            self.logger.error(f'Error occurred while clicking cyclelec link: {e}')
            Screenshot.capture(self.helper.driver, "click_cyclelec", "error")

    def verify_cyclelec_heading(self):
        """
            Author Name: Tejesh
            Method Name: verify_cyclelec_heading
            Method Description: Compares the Cyclelec page heading with the expected value
                                retrieved from Excel.
            Parameters: None
            Return Type: None
        """
        try:
            cyclelec_heading_text = read_data(excel_path, "Sheet1", 7, 'A')
            cyclelec_heading = self.helper.driver.find_element(*HomePageLocators.CYCLELEC_HEADING)
            self.helper.verify_text_match(cyclelec_heading.text, cyclelec_heading_text)
            self.logger.info(f'verified {cyclelec_heading.text}')
        except Exception as e:
            self.logger.error(f'Error occurred while verify cyclelec heading: {e}')
            Screenshot.capture(self.helper.driver, "verify_cyclelec_heading", "error")

    def select_size_on_avon_page(self):
        """
            Author Name: Tejesh
            Method Name: select_size_on_avon_page
            Method Description: Scrolls to and applies the 46T size filter on the Avon product page.
            Parameters: None
            Return Type: None
        """
        try:
            self.helper.js_scroll_into_view(HomePageLocators.SIZE_FILTER_BUTTON)
            self.helper.click_on_element(HomePageLocators.SIZE_FILTER_BUTTON)
            self.helper.click_on_element(HomePageLocators.SIZE_FILTER_OPTION_VALUE)
            self.logger.info('selected size 46T')
        except Exception as e:
            self.logger.error(f'Error occurred while selecting size on avon page: {e}')
            Screenshot.capture(self.helper.driver, "select_size", "error")

    def verify_avon_product_title(self):
        """
            Author Name: Tejesh
            Method Name: verify_avon_product_title
            Method Description: Verifies the product title of the first item in the Avon category
                                against the expected 'Waka Waka' heading from Excel.
            Parameters: None
            Return Type: None
        """
        try:
            self.helper.js_scroll_into_view(HomePageLocators.FIRST_PRODUCT_OF_AVON_CATEGORY)
            waka_waka_heading_text = read_data(excel_path, "Sheet1", 8, 'A')
            avon_product_title = self.helper.driver.find_element(*HomePageLocators.FIRST_PRODUCT_OF_AVON_CATEGORY)
            self.helper.verify_text_match(avon_product_title.text, waka_waka_heading_text)
            self.logger.info('verified 46T cycle title')
        except Exception as e:
            self.logger.error(f'Error occurred while verifying 46t product cycle title: {e}')
            Screenshot.capture(self.helper.driver, "46t_product", "error")

    def avon_46T_cycle_wishlist_workflow(self):
        """
            Author Name: Tejesh
            Method Name: avon_46T_cycle_wishlist_workflow
            Method Description: Orchestrates the workflow to navigate to Cyclelec, verify headings,
                                and apply a 46T size filter on the Avon product page.
            Parameters: None
            Return Type: None
        """
        self.scroll_to_footer()
        self.click_on_cyclelec_link()
        self.verify_cyclelec_heading()
        self.scroll_to_footer()
        self.click_on_avon_cycle_link()
        self.select_size_on_avon_page()
        self.verify_avon_product_title()

    def click_kids_cycles_link(self):
        """
            Author Name: Tejesh
            Method Name: click_kids_cycles_link
            Method Description: Locates and clicks the Kids Cycles link within the footer section.
            Parameters: None
            Return Type: None
        """
        try:
            self.helper.click_on_element(HomePageLocators.KIDS_CYCLES_LINKS)
            self.logger.info('clicked kids cycles link')
        except Exception as e:
            self.logger.error(f'Error occurred while clicking kids cycles: {e}')
            Screenshot.capture(self.helper.driver, "click_kids_cycles", "error")

    def click_international_button(self):
        """
            Author Name: Tejesh
            Method Name: click_international_button
            Method Description: Clicks the International Business button to navigate to the
                                global business section.
            Parameters: None
            Return Type: None
        """
        try:
            self.helper.click_on_element(HomePageLocators.INTERNATIONAL_BUSINESS_BUTTON)
            self.logger.info('clicked international button')
        except Exception as e:
            self.logger.error(f'Error occurred while clicking international button: {e}')
            Screenshot.capture(self.helper.driver, "click_international", "error")

    def verify_international_page_url(self):
        """
            Author Name: Tejesh
            Method Name: verify_international_page_url
            Method Description: Retrieves the expected international business URL from Excel and
                                verifies it against the current browser URL.
            Parameters: None
            Return Type: None
        """
        try:
            international_business_url = read_data(excel_path, "Sheet1", 9, 'A')
            international_url = self.helper.driver.current_url
            self.helper.verify_text_match(international_url, international_business_url)
            self.logger.info(f'verified {international_url}')
        except Exception as e:
            self.logger.error(f'Error occurred while verifying international url: {e}')
            Screenshot.capture(self.helper.driver, "verify_international_url", "error")

    def verify_international_url_workflow(self):
        """
            Author Name: Tejesh
            Method Name: verify_international_url_workflow
            Method Description: Orchestrates the navigation to the international business page
                                and validates the resulting URL.
            Parameters: None
            Return Type: None
        """
        self.scroll_to_footer()
        self.click_kids_cycles_link()
        self.click_international_button()
        self.verify_international_page_url()

    def click_ladies_cycle_link(self):
        """
            Author Name: Tejesh
            Method Name: click_ladies_cycle_link
            Method Description: Clicks the Ladies Cycles link located in the page footer.
            Parameters: None
            Return Type: None
        """
        try:
            self.helper.click_on_element(HomePageLocators.LADIES_CYCLES_LINK)
            self.logger.info('clicked on ladies cycles link')
        except Exception as e:
            self.logger.error(f'Error occurred while clicking ladies cycles link: {e}')
            Screenshot.capture(self.helper.driver, "click_ladies_cycle_link", "error")

    def click_avon_navbar_logo(self):
        """
            Author Name: Tejesh
            Method Name: click_avon_navbar_logo
            Method Description: Clicks the main Avon logo in the navigation bar to return to the home page.
            Parameters: None
            Return Type: None
        """
        try:
            self.helper.click_on_element(HomePageLocators.AVON_NAV_LOGO)
            self.logger.info('clicked avon logo in the nav bar')
        except Exception as e:
            self.logger.error(f'Error occurred while clicking avon nav bar logo: {e}')
            Screenshot.capture(self.helper.driver, "click_avon_nav_logo", "error")

    def verify_home_page_url(self):
        """
            Author Name: Tejesh
            Method Name: verify_home_page_url
            Method Description: Validates that the current URL matches the expected home page
                                URL defined in the Excel data.
            Parameters: None
            Return Type: None
        """
        try:
            home_page_url = read_data(excel_path, "Sheet1", 15, 'A')
            self.helper.verify_text_match(self.helper.driver.current_url, home_page_url)
            self.logger.info(f'verified home page url')
        except Exception as e:
            self.logger.error(f'Error occurred while verifying home page url: {e}')
            Screenshot.capture(self.helper.driver, "verify_homepage_url", "error")

    def ladies_cycles_section_workflow(self):
        """
            Author Name: Tejesh
            Method Name: ladies_cycles_section_workflow
            Method Description: Orchestrates navigation to the ladies' section and uses the
                                logo to return home and verify the URL.
            Parameters: None
            Return Type: None
        """
        self.scroll_to_footer()
        self.click_ladies_cycle_link()
        self.click_avon_navbar_logo()
        self.verify_home_page_url()

    def click_cambio_brand_link(self):
        """
            Author Name: Tejesh
            Method Name: click_cambio_brand_link
            Method Description: Clicks the Cambio brand link and switches focus to the latest window.
            Parameters: None
            Return Type: None
        """
        try:
            self.helper.click_on_element(HomePageLocators.CAMBIO_BRAND_LINK)
            self.helper.switch_to_latest_window()
            self.logger.info('clicked cambio')
        except Exception as e:
            self.logger.error(f'Error occurred while clicking cambio: {e}')
            Screenshot.capture(self.helper.driver, "click_cambio", "error")

    def verify_cambio_url(self):
        """
            Author Name: Tejesh
            Method Name: verify_cambio_url
            Method Description: Validates the Cambio page URL using expected data from
                                the configuration and Excel.
            Parameters: None
            Return Type: None
        """
        try:
            cambio_page_url = read_data(read_config("path", "excel"), "Sheet1", 20, 'A')
            cambio_url = self.helper.driver.current_url
            self.helper.verify_text_match(cambio_url, cambio_page_url)
            self.logger.info(f'verified cambio url : {cambio_page_url}')
        except Exception as e:
            self.logger.error(f'Error while verifying cambio page url: {e}')
            Screenshot.capture(self.helper.driver, "verify_cambio_url", "error")

    def cambio_url_verify_workflow(self):
        """
            Author Name: Tejesh
            Method Name: cambio_url_verify_workflow
            Method Description: Orchestrates the footer navigation to the Cambio brand
                                and performs URL verification.
            Parameters: None
            Return Type: None
        """
        self.scroll_to_footer()
        self.click_cambio_brand_link()
        self.verify_cambio_url()