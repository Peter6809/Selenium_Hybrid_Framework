from uistore.categories_links_locators import CategoriesLinksLocators
from utilities.web_actions import WebDriverHelper
from utilities.excel_reader import read_data
from utilities.config_reader import read_config
from utilities.screenshot import Screenshot
from utilities.highlight_screenshot import HighlightScreenshot

class CategoriesLinksPage :

    def __init__(self, driver, logger):
        """
            Author Name: Tejesh
            Method Name: __init__
            Method Description: Initializes the CategoriesLinksPage with a WebDriver helper
                                and a logger instance for tracking navigation actions.
            Parameters: driver (WebDriver): The Selenium WebDriver instance.
                        logger (Logger): The logger instance for recording execution logs.
            Return Type: None
        """
        self.helper = WebDriverHelper(driver)
        self.logger = logger

    def navigate_through_pages_and_verify_urls(self):
        """
            Author Name: Tejesh
            Method Name: navigate_through_pages_and_verify_urls
            Method Description: Iterates through category links, highlights them, navigates to
                                each page, and verifies the current URL against expected
                                values from the configuration and Excel data.
            Parameters: None
            Return Type: None
        """
        try:
            prefix_url = read_config("prefix","prefix")
            suffix_urls = []
            locators = [CategoriesLinksLocators.MTB_SINGLE_SPEED_LINK,
                        CategoriesLinksLocators.MTB_GEARED_LINK,
                        CategoriesLinksLocators.LADIES_CYCLES_LINK,
                        CategoriesLinksLocators.KIDS_CYCLE_LINK,
                        CategoriesLinksLocators.ELECTRIC_CYCLE_LINK,
                        CategoriesLinksLocators.FAT_BIKE_LINK,
                        CategoriesLinksLocators.ROADSTER_CYCLES_LINK]
            category_urls = []

            for i in range(1,8) :
                cell_value = read_data(read_config("path","excel"),
                                                   "Sheet1",
                                                    i,'C')
                url = str(prefix_url)+str(cell_value)
                category_urls.append(url)

            self.logger.info(f'{category_urls}')

            for locator, expected_url in zip(locators, category_urls):
                self.helper.js_scroll_into_view(locator)
                HighlightScreenshot.highlight_screenshot(self.helper.driver,locator,"category_page")
                self.helper.click_with_JS(locator)
                current_url = self.helper.driver.current_url
                self.helper.verify_text_match(current_url, expected_url)
                self.logger.info(f'verified {expected_url}')
                self.helper.driver.back()

        except Exception as e:
            self.logger.error(f'Error while navigating through category pages: {e}')
