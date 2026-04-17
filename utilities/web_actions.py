from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys
from selenium.common.exceptions import WebDriverException, TimeoutException
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class WebDriverHelper:
    def __init__(self, driver, timeout=20):
        """
            Author Name : Tejesh
            Method Name: __init__
            Method Description: Initializes the helper class with the browser driver and explicit wait timeout.
            Parameters: driver (WebDriver), timeout (int)
            Return Type: None
        """
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def _find(self, locator, condition=EC.visibility_of_element_located):
        """
            Author Name : Tejesh
            Method Name: _find
            Method Description: Internal helper that waits for an element based on a specific condition.
            Parameters: locator (tuple), condition (ExpectedCondition)
            Return Type: WebElement
        """
        try:
            return self.wait.until(condition(locator))
        except (WebDriverException, TimeoutException) as e:
            raise Exception(f"Element {locator} not found or not visible within timeout: {e}")

    def click_on_element(self, locator):
        """
            Author Name : Tejesh
            Method Name: click_on_element
            Method Description: Waits for an element to be clickable and performs a click.
            Parameters: locator (tuple)
            Return Type: None
        """
        try:
            self._find(locator, EC.element_to_be_clickable).click()
        except Exception as e:
            raise Exception(f"Click action failed on {locator}: {e}")

    def input_text(self, locator, text):
        """
            Author Name : Tejesh
            Method Name: input_text
            Method Description: Finds an element and inputs the provided text.
            Parameters: locator (tuple), text (str)
            Return Type: None
        """
        try:
            self._find(locator).send_keys(text)
        except Exception as e:
            raise Exception(f"Failed to send keys to {locator}: {e}")

    def click_with_JS(self, locator):
        """
            Author Name : Tejesh
            Method Name: click_with_JS
            Method Description: Performs a click action using JavaScript execution.
            Parameters: locator (tuple)
            Return Type: None
        """
        try:
            element= self._find(locator, EC.element_to_be_clickable)
            self.driver.execute_script("arguments[0].click();", element)
        except Exception as e:
            raise Exception(f"JavaScript click failed on {locator}: {e}")

    def js_scroll_into_view(self, locator):
        """
            Author Name : Tejesh
            Method Name: js_scroll_into_view
            Method Description: Scrolls the page until the element is visible using JavaScript.
            Parameters: locator (tuple)
            Return Type: None
        """
        try:
            element= self._find(locator)
            self.driver.execute_script("arguments[0].scrollIntoView(true);", element)
        except Exception as e:
            raise Exception(f"Failed to scroll to element {locator}: {e}")

    def hover_over_element(self, locator):
        """
            Author Name : Tejesh
            Method Name: hover_over_element
            Method Description: Moves the mouse cursor to the specified element.
            Parameters: locator (tuple)
            Return Type: None
        """
        try:
            element= self._find(locator)
            ActionChains(self.driver).move_to_element(element).perform()
        except Exception as e:
            raise Exception(f"Hover action failed on {locator}: {e}")

    def switch_to_latest_window(self):
        """
            Author Name : Tejesh
            Method Name: switch_to_latest_window
            Method Description: Changes the driver context to the last opened window/tab.
            Parameters: None
            Return Type: None
        """
        try:
            self.driver.switch_to.window(self.driver.window_handles[-1])
        except Exception as e:
            raise Exception(f"Switching to latest window failed: {e}")

    def verify_text_match(self, actual, expected):
        """
            Author Name : Tejesh
            Method Name: verify_text_match
            Method Description: Asserts that the actual text contains the expected text string.
            Parameters: actual (str), expected (str)
            Return Type: None
        """
        try:
            assert expected in actual
        except AssertionError:
            raise Exception(f"Validation failed: '{actual}' not found in '{expected}'")
        except Exception as e:
            raise Exception(f"An error occurred during verification: {e}")

    def get_elements_by_xpath(self, locator):
        """
        Author Name: Tejesh
        Method Name: get_elements_by_xpath
        Method Description: Finds multiple web elements using the provided locator and
                            returns the total count of elements found.
        Parameters: locator (tuple): The locator tuple (e.g., By.XPATH, "path") used to find elements.
        Return Type: int (Returns the number of elements matching the locator).
        """
        try:
            elements = self.driver.find_elements(*locator)
            return len(elements)
        except Exception as e:
            raise Exception(f"An error occurred while getting elements by xpath: {e}")

    def select_dropdown(self, locator, option):
        """
        Author Name: Tejesh
        Method Name: select_dropdown
        Method Description: Locates a dropdown element and selects an option based on its
                            visible text.
        Parameters: locator (tuple): The locator tuple used to find the dropdown element.
                    option (str): The visible text of the option to be selected.
        Return Type: None
        """
        try:
            dropdown = self._find(locator)
            select = Select(dropdown)
            select.select_by_visible_text(option)
        except Exception as e:
            raise Exception(f"An error occurred while selecting dropdown: {e}")