import unittest
import pytest
from base import BaseTest
from pages.avon_zap_dk_page import AvonZapDKPage
from utilities.config_reader import read_config
from utilities.logger import configure_logging
from pages.home_page import HomePage
from pages.categories_link_page import CategoriesLinksPage
from pages.by_category_page import ByCategoryPage
from pages.e_world_brand_page import EworldBrandPage
from pages.mtb_geared_page import MTBgearedPage
from pages.fat_bike_page import FatBikePage
from pages.electric_cycles_page import ElectricCyclesPage
from pages.outdoor_gym_page import OutDoorGymPage

logger = configure_logging()
url = read_config("default", "url")

class TestPage(BaseTest):

    def setUp(self):
        """
            Author Name: Tejesh
            Method Name: setUp
            Method Description: Initializes the WebDriver, starts the screen recording for the
                                current test method, and navigates to the application URL.
            Parameters: None
            Return Type: None
        """
        self.driver = self.setUpDriver()
        self.start_recording(self._testMethodName)
        self.driver.get(url)

    def tearDown(self):
        """
            Author Name: Tejesh
            Method Name: tearDown
            Method Description: Stops the screen recording for the current test and closes
                                the browser instance.
            Parameters: None
            Return Type: None
        """
        self.stop_recording(self._testMethodName)
        if self.driver:
            self.driver.quit()

    @pytest.mark.order(1)
    # @unittest.skip
    def test_page_title(self):
        """
            Author Name: Tejesh
            Method Name: test_page_title
            Method Description: Validates that the browser title contains the expected string 'Avon'.
            Parameters: None
            Return Type: None
        """
        expected_title = "Avon"
        actual_title = self.driver.title
        self.assertIn(expected_title, actual_title)

    @pytest.mark.order(2)
    # @unittest.skip
    def test_count_brand_links(self):
        """
            Author Name: Tejesh
            Method Name: test_count_brand_links
            Method Description: Navigates to the footer to verify the brand section heading
                                and counts the available brand links.
            Parameters: None
            Return Type: None
        """
        self.home = HomePage(self.driver, logger)
        self.home.scroll_to_footer()
        self.home.verify_cycles_by_brand_heading()
        self.home.count_brand_links()

    @pytest.mark.order(3)
    # @unittest.skip
    def test_navigate_urls(self):
        """
            Author Name: Tejesh
            Method Name: test_navigate_urls
            Method Description: Iterates through category links to verify that all page
                                URLs are loading correctly.
            Parameters: None
            Return Type: None
        """
        self.category = CategoriesLinksPage(self.driver, logger)
        self.category.navigate_through_pages_and_verify_urls()

    @pytest.mark.order(4)
    # @unittest.skip
    def test_click_first_product_on_avon_brand(self):
        """
            Author Name: Tejesh
            Method Name: test_click_first_product_on_avon_brand
            Method Description: Executes the workflow to click on the first product specifically
                                listed under the Avon brand.
            Parameters: None
            Return Type: None
        """
        self.home = HomePage(self.driver, logger)
        self.home.click_first_product_on_avon_brand()

    @pytest.mark.order(5)
    # @unittest.skip
    def test_verify_treadmill_heading(self):
        """
            Author Name: Tejesh
            Method Name: test_verify_treadmill_heading
            Method Description: Navigates through the treadmill workflow and verifies the
                                presence of the correct heading.
            Parameters: None
            Return Type: None
        """
        self.home = HomePage(self.driver, logger)
        self.home.treadmill_workflow()

    @pytest.mark.order(6)
    # @unittest.skip
    def test_verify_fitness_machine_page_url(self):
        """
            Author Name: Tejesh
            Method Name: test_verify_fitness_machine_page_url
            Method Description: Verifies the URL for the fitness machine page after returning
                                from the treadmill workflow.
            Parameters: None
            Return Type: None
        """
        self.home = HomePage(self.driver, logger)
        self.home.back_from_treadmill_workflow()

    @pytest.mark.order(7)
    # @unittest.skip
    def test_verify_e_world_page_url_and_click_email(self):
        """
            Author Name: Tejesh
            Method Name: test_verify_e_world_page_url_and_click_email
            Method Description: Validates the E-World page URL and interacts with the email link.
            Parameters: None
            Return Type: None
        """
        self.home = HomePage(self.driver, logger)
        self.home.e_world_workflow()

    @pytest.mark.order(8)
    # @unittest.skip
    def test_price_filter_in_roadster_section(self):
        """
            Author Name: Tejesh
            Method Name: test_price_filter_in_roadster_section
            Method Description: Applies price filters in the Roadster section and verifies
                                the first product heading.
            Parameters: None
            Return Type: None
        """
        self.roadster = ByCategoryPage(self.driver, logger)
        self.roadster.verify_first_product_heading_in_roadster_section_workflow()

    @pytest.mark.order(9)
    # @unittest.skip
    def test_verify_blogs_heading(self):
        """
            Author Name: Tejesh
            Method Name: test_verify_blogs_heading
            Method Description: Navigates to the blogs section and verifies the main heading text.
            Parameters: None
            Return Type: None
        """
        self.blog = ByCategoryPage(self.driver, logger)
        self.blog.blogs_workflow()

    @pytest.mark.order(10)
    # @unittest.skip
    def test_avon_cycle_with_46T_size(self):
        """
            Author Name: Tejesh
            Method Name: test_avon_cycle_with_46T_size
            Method Description: Executes the wishlist workflow for an Avon cycle using a
                                46T size specific filter.
            Parameters: None
            Return Type: None
        """
        self.size = HomePage(self.driver, logger)
        self.size.avon_46T_cycle_wishlist_workflow()

    @pytest.mark.order(11)
    # @unittest.skip
    def test_verify_international_url(self):
        """
            Author Name: Tejesh
            Method Name: test_verify_international_url
            Method Description: Verifies the URL redirection and content for the International section.
            Parameters: None
            Return Type: None
        """
        self.international = HomePage(self.driver, logger)
        self.international.verify_international_url_workflow()

    @pytest.mark.order(12)
    # @unittest.skip
    def test_product_with_colour_filter(self):
        """
            Author Name: Tejesh
            Method Name: test_product_with_colour_filter
            Method Description: Validates that the product listing correctly filters by
                                the selected color.
            Parameters: None
            Return Type: None
        """
        self.color = ByCategoryPage(self.driver, logger)
        self.color.product_colour_filter_workflow()

    @pytest.mark.order(13)
    # @unittest.skip
    def test_kids_cycles_sort_menu(self):
        """
            Author Name: Tejesh
            Method Name: test_kids_cycles_sort_menu
            Method Description: Tests the sorting functionality within the Kids Cycles category.
            Parameters: None
            Return Type: None
        """
        self.kids = ByCategoryPage(self.driver, logger)
        self.kids.kids_cycles_workflow()

    @pytest.mark.order(14)
    # @unittest.skip
    def test_store_locator(self):
        """
            Author Name: Tejesh
            Method Name: test_store_locator
            Method Description: Verifies the functionality of the store locator on the
                                E-World Brand page.
            Parameters: None
            Return Type: None
        """
        self.store = EworldBrandPage(self.driver, logger)
        self.store.store_locator_workflow()

    @pytest.mark.order(15)
    # @unittest.skip
    def test_ladies_cycles_section(self):
        """
            Author Name: Tejesh
            Method Name: test_ladies_cycles_section
            Method Description: Validates the navigation and content of the Ladies Cycles section.
            Parameters: None
            Return Type: None
        """
        self.ladies = HomePage(self.driver, logger)
        self.ladies.ladies_cycles_section_workflow()

    @pytest.mark.order(16)
    # @unittest.skip
    def test_coupon_error_message(self):
        """
            Author Name: Tejesh
            Method Name: test_coupon_error_message
            Method Description: Verifies the error message displayed when an invalid
                                coupon is applied to the cart.
            Parameters: None
            Return Type: None
        """
        self.coupon = MTBgearedPage(self.driver, logger)
        self.coupon.verify_coupon_error_message_workflow()

    @pytest.mark.order(17)
    # @unittest.skip
    def test_fat_bike_accessories(self):
        """
            Author Name: Tejesh
            Method Name: test_fat_bike_accessories
            Method Description: Checks stock status and details for accessories in the
                                Fat Bike section.
            Parameters: None
            Return Type: None
        """
        self.fatbike = FatBikePage(self.driver, logger)
        self.fatbike.verify_stock_status_workflow()

    @pytest.mark.order(18)
    # @unittest.skip
    def test_verify_multi_filter(self):
        """
            Author Name: Tejesh
            Method Name: test_verify_multi_filter
            Method Description: Tests applying multiple filters simultaneously in the
                                Electric Cycles category.
            Parameters: None
            Return Type: None
        """
        self.electric = ElectricCyclesPage(self.driver, logger)
        self.electric.verify_multi_filter_workflow()

    @pytest.mark.order(19)
    # @unittest.skip
    def test_verify_cambio_url(self):
        """
            Author Name: Tejesh
            Method Name: test_verify_cambio_url
            Method Description: Verifies that the Cambio section link redirects to the correct URL.
            Parameters: None
            Return Type: None
        """
        self.cambio = HomePage(self.driver, logger)
        self.cambio.cambio_url_verify_workflow()

    @pytest.mark.order(20)
    # @unittest.skip
    def test_avon_zap_dk(self):
        """
            Author Name: Tejesh
            Method Name: test_avon_zap_dk
            Method Description: Validates the 'Enquire Now' workflow for the Avon Zap DK product.
            Parameters: None
            Return Type: None~
        """
        self.zap = AvonZapDKPage(self.driver, logger)
        self.zap.enquire_now_workflow()

    @pytest.mark.order(21)
    # @unittest.skip
    def test_e_cargo_url(self):
        """
            Author Name: Tejesh
            Method Name: test_e_cargo_url
            Method Description: Verifies the E-Cargo specific workflow on the Zap DK page.
            Parameters: None
            Return Type: None
        """
        self.cargo = AvonZapDKPage(self.driver, logger)
        self.cargo.e_cargo_now_workflow()

    @pytest.mark.order(22)
    # @unittest.skip
    def test_outdoor_gym_heading_verify(self):
        """
            Author Name: Tejesh
            Method Name: test_outdoor_gym_heading_verify
            Method Description: Verifies the section heading for the Outdoor Gym category.
            Parameters: None
            Return Type: None
        """
        self.gym = OutDoorGymPage(self.driver, logger)
        self.gym.outdoor_gym_workflow()
