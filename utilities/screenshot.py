import datetime
from pathlib import Path
from selenium.webdriver.remote.webdriver import WebDriver
from utilities.config_reader import read_config

class Screenshot:
    @classmethod
    def _prepare_path(cls, category: str, name: str) -> Path:
        """
        Author Name: Tejesh
        Method Name: _prepare_path
        Method Description: Fetches base and sub-directory paths from the configuration,
                            creates the necessary directories, and generates a unique
                            timestamped filename with appropriate prefixes.
        Parameters: category (str): The type of screenshot (e.g., 'success', 'error', 'element').
                    name (str): The base name for the screenshot file.
        Return Type: Path (Returns a pathlib.Path object pointing to the target file location).
        """

        base_path = Path(read_config("path", "base_screenshot_dir"))

        config_map = {
            "success": "success_subdir",
            "error": "error_subdir",
            "element": "element_subdir"
        }

        subdir_name = read_config("path", config_map.get(category, ""))
        target_dir = base_path / subdir_name if subdir_name else base_path

        target_dir.mkdir(parents=True, exist_ok=True)

        prefix_map = {
            "error": "error_",
            "success": "success_",
            "element": "ELE_"
        }
        prefix = prefix_map.get(category, "")

        timestamp = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        return target_dir / f"{prefix}{name}_{timestamp}.png"

    @staticmethod
    def capture(driver: WebDriver, name: str, category: str = "success"):
        """
        Author Name: Tejesh
        Method Name: capture
        Method Description: Captures a full browser screenshot and saves it to a path
                            determined by the configuration and category.
        Parameters: driver (WebDriver): The Selenium WebDriver instance.
                    name (str): The name to assign to the screenshot.
                    category (str): The category folder to save in (default is "success").
        Return Type: Path/None (Returns the absolute Path if successful, otherwise None).
        """
        path = Screenshot._prepare_path(category, name)
        try:
            driver.save_screenshot(str(path))
            print(f"Screenshot saved: {path.name}")
            return path.absolute()
        except Exception as e:
            print(f"Capture failed: {e}")

    @staticmethod
    def capture_element(driver: WebDriver, locator: tuple, name: str):
        """
        Author Name: Tejesh
        Method Name: capture_element
        Method Description: Locates a specific web element and captures a screenshot of only
                            that element, saving it to the configured 'element' directory.
        Parameters: driver (WebDriver): The Selenium WebDriver instance.
                    locator (tuple): The locator (By, value) for the specific element.
                    name (str): The name to assign to the element screenshot.
        Return Type: Path/None (Returns the absolute Path if successful, otherwise None).
        """
        path = Screenshot._prepare_path("element", name)
        try:
            element = driver.find_element(*locator)
            element.screenshot(str(path))
            print(f"Element screenshot saved: {path.name}")
            return path.absolute()
        except Exception as e:
            print(f"Element capture failed: {e}")
