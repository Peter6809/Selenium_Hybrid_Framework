import os
import datetime
from utilities.config_reader import read_config


class HighlightScreenshot:
    @staticmethod
    def highlight_screenshot(driver, locator, name):
        """
        Author Name: Tejesh
        Method Name: highlight_screenshot
        Method Description: Highlights a specific web element using JavaScript styling and captures
                            a screenshot saved to a directory defined in the configuration file.
        Parameters: driver (WebDriver): The Selenium WebDriver instance.
                    locator (tuple): The locator tuple (e.g., By.ID, "value") used to find the element.
                    name (str): A descriptive name used to identify the saved screenshot file.
        Return Type: str (Returns the absolute path of the saved screenshot or an error message).
        """
        try:
            base_dir = read_config("path", "base_screenshot_dir")
            sub_dir = read_config("path", "highlight_subdir")

            save_path = os.path.join(base_dir, sub_dir)
            os.makedirs(save_path, exist_ok=True)

            timestamp = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
            filename = f"highlight_{name}_{timestamp}.png"
            full_screenshot_path = os.path.join(save_path, filename)

            element = driver.find_element(*locator)
            neon_style = "border: 3px solid #FFD700; box-shadow: 0 0 15px #FF3131;"

            driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
            driver.execute_script(f"arguments[0].style.cssText += '{neon_style}';", element)

            driver.save_screenshot(full_screenshot_path)

            driver.execute_script("arguments[0].style.border=''; arguments[0].style.boxShadow='';", element)

            print(f"Highlighted screenshot saved at: {full_screenshot_path}")
            return os.path.abspath(full_screenshot_path)

        except Exception as e:
            print(f"Highlight capture failed: {e}")
            return f"Error: {e}"
